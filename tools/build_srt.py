#!/usr/bin/env python3
"""Render Vietnamese text groups and their source cue references as SubRip."""

import argparse
import csv
import textwrap
from pathlib import Path

from verify_timing import MAP_HEADER, read_srt


def build(source_path: Path, drafts: list[Path]) -> tuple[str, list[list[int | str]]]:
    source = read_srt(source_path)
    wrapper = textwrap.TextWrapper(width=48, break_long_words=False, break_on_hyphens=False)
    next_source = 1
    blocks = []
    mapping = []

    for draft in drafts:
        with draft.open(encoding="utf-8-sig", newline="") as handle:
            rows = csv.reader(handle, delimiter="\t", quoting=csv.QUOTE_NONE)
            for line_number, row in enumerate(rows, start=1):
                location = f"{draft.name}, line {line_number}"
                if len(row) != 3 or any(not column.isascii() or not column.isdecimal() for column in row[:2]):
                    raise ValueError(f"{location} must have two source cue numbers and a text field")
                first, last = map(int, row[:2])
                if first != next_source or not first <= last <= len(source):
                    raise ValueError(f"{location} must start at source cue {next_source} and end by {len(source)}")
                next_source = last + 1

                dialogue = " ".join(row[2].split())
                if not dialogue:
                    mapping.append([first, last, ""])
                    continue

                number = len(blocks) + 1
                start = source[first - 1].start
                end = max(source[first - 1:last], key=lambda cue: cue.end_ms).end
                blocks.append(f"{number}\n{start} --> {end}\n{wrapper.fill(dialogue)}")
                mapping.append([first, last, number])

    if next_source != len(source) + 1:
        raise ValueError(f"Translation stops before source cue {next_source}")
    if not blocks:
        raise ValueError("Translation must contain at least one spoken cue")
    return "\n\n".join(blocks) + "\n", mapping


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("mapping", type=Path)
    parser.add_argument("drafts", type=Path, nargs="+", help="UTF-8 TSV drafts in source cue order")
    args = parser.parse_args()

    inputs = {args.source.resolve(), *(draft.resolve() for draft in args.drafts)}
    destinations = {args.output.resolve(), args.mapping.resolve()}
    if len(destinations) != 2 or inputs & destinations:
        parser.error("SRT and map destinations must be distinct paths outside the inputs")

    try:
        subtitle, mapping = build(args.source, args.drafts)
        args.output.write_text(subtitle, encoding="utf-8", newline="\n")
        with args.mapping.open("w", encoding="utf-8", newline="") as handle:
            writer = csv.writer(handle, delimiter="\t", lineterminator="\n", quoting=csv.QUOTE_NONE)
            writer.writerow(MAP_HEADER)
            writer.writerows(mapping)
    except (OSError, ValueError) as error:
        parser.exit(1, f"Error: {error}\n")

    print(f"Wrote {sum(bool(row[2]) for row in mapping)} subtitle cues and {len(mapping)} mapping rows.")


if __name__ == "__main__":
    main()
