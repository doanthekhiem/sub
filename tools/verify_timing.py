#!/usr/bin/env python3
"""Check a translated SubRip file against exact source boundaries and a TSV map."""

import argparse
import csv
import math
import re
import sys
import unicodedata
from dataclasses import dataclass
from pathlib import Path


TIMESTAMP = r"[0-9]{2,}:[0-5][0-9]:[0-5][0-9],[0-9]{3}"
TIMING_LINE = re.compile(rf"({TIMESTAMP})[ \t]+-->[ \t]+({TIMESTAMP})")
CUE_NUMBER = re.compile(r"[0-9]+")
READING_UNIT = re.compile(r"[^\W_]+")
SENTENCE_END = re.compile(r"""[.!?…]+(?=[”»’"')\]]*(?:\s|$))""")
NAME_SUFFIX_DOT = re.compile(r"\b(Jr|Sr)\.(?=\s)", re.IGNORECASE)
MAP_HEADER = ["source_first", "source_last", "output_cue"]


@dataclass(frozen=True)
class Cue:
    number: int
    start: str
    end: str
    start_ms: int
    end_ms: int
    text: str


def milliseconds(timestamp: str) -> int:
    hours, minutes, seconds, fraction = map(int, re.split("[:,]", timestamp))
    return ((hours * 60 + minutes) * 60 + seconds) * 1000 + fraction


def read_srt(path: Path) -> list[Cue]:
    content = path.read_text(encoding="utf-8-sig").strip("\n")
    blocks = re.split(r"\n[ \t]*\n(?:[ \t]*\n)*", content)
    cues = []
    for number, block in enumerate(blocks, start=1):
        lines = block.splitlines()
        location = f"{path.name}, block {number}"
        if len(lines) < 3 or not "\n".join(lines[2:]).strip():
            raise ValueError(f"{location} must contain a number, timestamps and text")
        if not CUE_NUMBER.fullmatch(lines[0]) or int(lines[0]) != number:
            raise ValueError(f"{location} must have cue number {number}")
        timing = TIMING_LINE.fullmatch(lines[1])
        if not timing:
            raise ValueError(f"{location} has an invalid SubRip timestamp line")
        start, end = timing.groups()
        start_ms, end_ms = milliseconds(start), milliseconds(end)
        if end_ms <= start_ms:
            raise ValueError(f"{location} must end after it starts")
        if cues and start_ms < cues[-1].start_ms:
            raise ValueError(f"{location} starts before the preceding cue starts")
        cues.append(Cue(number, start, end, start_ms, end_ms, "\n".join(lines[2:])))
    return cues


def verify_dubbing(cues: list[Cue]) -> None:
    for cue in cues:
        if "\n" in cue.text:
            raise ValueError(f"Output cue {cue.number} has more than one text line")
        text = NAME_SUFFIX_DOT.sub(r"\1", cue.text)
        if len(SENTENCE_END.findall(text)) > 1:
            raise ValueError(f"Output cue {cue.number} has more than one sentence")


def verify_map(path: Path, source: list[Cue], output: list[Cue]) -> tuple[int, int, list[str]]:
    next_source = 1
    next_output = 1
    skipped_groups = 0
    skipped_cues = 0
    nonfinal_ends = []
    with path.open(encoding="utf-8-sig", newline="") as handle:
        rows = csv.reader(handle, delimiter="\t", quoting=csv.QUOTE_NONE)
        if next(rows, None) != MAP_HEADER:
            raise ValueError(f"{path.name} must start with the TSV header {MAP_HEADER}")

        for line_number, row in enumerate(rows, start=2):
            location = f"{path.name}, line {line_number}"
            if len(row) != 3 or any(not CUE_NUMBER.fullmatch(field) for field in row[:2]):
                raise ValueError(f"{location} must have two source cue numbers and an output field")
            first, last = map(int, row[:2])
            if first != next_source or not first <= last <= len(source):
                raise ValueError(
                    f"{location} maps source cues {first}-{last}. "
                    f"Expected a range starting at {next_source} and ending by {len(source)}"
                )
            next_source = last + 1

            if not row[2]:
                skipped_groups += 1
                skipped_cues += last - first + 1
                continue
            if not CUE_NUMBER.fullmatch(row[2]) or int(row[2]) != next_output:
                raise ValueError(f"{location} must map to output cue {next_output} or omit the output")
            if next_output > len(output):
                raise ValueError(f"{location} maps to missing output cue {next_output}")

            target = output[next_output - 1]
            first_cue, last_cue = source[first - 1], source[last - 1]
            latest_end = max(source[first - 1:last], key=lambda cue: cue.end_ms)
            if (target.start, target.end) != (first_cue.start, latest_end.end):
                raise ValueError(
                    f"Output cue {next_output} differs from source cues {first}-{last}. "
                    f"Expected {first_cue.start} --> {latest_end.end}, "
                    f"found {target.start} --> {target.end}"
                )

            if latest_end.end_ms > last_cue.end_ms:
                nonfinal_ends.append(
                    f"Output cue {next_output}, source cues {first}-{last}. "
                    f"End {latest_end.end} comes from source cue {latest_end.number} "
                    f"({latest_end.end_ms - last_cue.end_ms} ms after source cue {last})"
                )
            next_output += 1

    if next_source != len(source) + 1:
        raise ValueError(f"The map stops before source cue {next_source}")
    if next_output != len(output) + 1:
        raise ValueError(f"The map stops before output cue {next_output}")
    return skipped_groups, skipped_cues, nonfinal_ends


def report_timing(label: str, cues: list[Cue]) -> None:
    overlaps = [
        current.end_ms - following.start_ms
        for current, following in zip(cues, cues[1:])
        if current.end_ms > following.start_ms
    ]
    min_duration = min(cue.end_ms - cue.start_ms for cue in cues) / 1000
    max_duration = max(cue.end_ms - cue.start_ms for cue in cues) / 1000
    end = max(cues, key=lambda cue: cue.end_ms).end
    print(f"{label}   {len(cues)} cues, {cues[0].start} to {end}, {min_duration:.2f}-{max_duration:.2f} s per cue")
    print(f"         {len(overlaps)} adjacent overlaps, {max(overlaps, default=0)} ms longest")


def report_reading_pace(cues: list[Cue], threshold: float, limit: int) -> None:
    fast_cues = []
    fast_before_next = []
    for index, cue in enumerate(cues):
        units = len(READING_UNIT.findall(unicodedata.normalize("NFC", cue.text)))
        duration = (cue.end_ms - cue.start_ms) / 1000
        rate = units / duration
        if rate > threshold:
            fast_cues.append((rate, cue, duration))
            continue

        if index + 1 < len(cues):
            next_start = cues[index + 1].start_ms
            if next_start < cue.end_ms:
                available = (next_start - cue.start_ms) / 1000
                adjusted_rate = units / available if available else math.inf
                if adjusted_rate > threshold:
                    fast_before_next.append((adjusted_rate, cue, available))

    print(f"Pace estimate   {threshold:g} written units/s threshold")
    for label, findings in (
        ("Within the full cue", fast_cues),
        ("Additional cues above threshold if read before the next cue starts", fast_before_next),
    ):
        print(f"  {label}   {len(findings)}")
        ordered = sorted(findings, key=lambda finding: finding[0], reverse=True)
        for rate, cue, duration in ordered[:limit]:
            preview = " ".join(cue.text.split())
            print(f"    Cue {cue.number} ({cue.start}, {duration:.2f} s)   {rate:.2f} units/s   {preview}")
        if len(findings) > limit:
            print(f"    {len(findings) - limit} more. Increase --limit to display them.")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path, help="Source SRT, encoded as UTF-8")
    parser.add_argument("output", type=Path, help="Translated SRT, encoded as UTF-8")
    parser.add_argument("mapping", type=Path, help="TSV map documenting source cue groups")
    parser.add_argument("--dubbing", action="store_true", help="Require one text line and at most one sentence per cue")
    parser.add_argument("--pace", type=float, default=4.5, help="Written units per second (default 4.5)")
    parser.add_argument("--limit", type=int, default=12, help="Maximum displayed items per pace list (default 12)")
    args = parser.parse_args()
    if not math.isfinite(args.pace) or args.pace <= 0:
        parser.error("--pace must be a finite positive number")
    if args.limit < 0:
        parser.error("--limit must be nonnegative")

    try:
        source = read_srt(args.source)
        output = read_srt(args.output)
        if args.dubbing:
            verify_dubbing(output)
        skipped_groups, skipped_cues, nonfinal_ends = verify_map(args.mapping, source, output)
    except (OSError, ValueError, csv.Error) as error:
        print(f"FAIL   {error}", file=sys.stderr)
        return 1

    print("PASS   All output timestamps match their mapped source boundaries exactly.")
    if args.dubbing:
        print("       Every output cue has one text line and at most one sentence.")
    print(f"       The map covers every cue, with {skipped_cues} source cues omitted in {skipped_groups} groups.")
    report_timing("Source", source)
    report_timing("Output", output)
    print(f"Groups using the end timestamp of an earlier source cue   {len(nonfinal_ends)}")
    for finding in nonfinal_ends:
        print(f"  {finding}")
    report_reading_pace(output, args.pace, args.limit)
    return 0


if __name__ == "__main__":
    if sys.stdout.encoding:
        sys.stdout.reconfigure(errors="backslashreplace")
    raise SystemExit(main())
