# Biên bản kiểm định

## Ngôn ngữ

Hai agent biên dịch phụ trách phần giữa và cuối. Người điều phối dịch phần mở đầu và ráp toàn bài. Agent kiểm định ngôn ngữ đọc độc lập cả bản ráp, đối chiếu theo nhóm cue và đọc liền qua hai ranh giới giữa các phần.

- Đã xác nhận 15 cue lược trong 14 nhóm chỉ chứa từ đệm. Các câu hỏi có nội dung và lời tự đính chính về thực tại trong phần Kant được giữ lại.
- Đã sửa quan hệ điều kiện ở cue nguồn 190–193, cách nói về lý thuyết cuối trong phần Freud ở 419–421 và hai mục đích khi phát triển Kabbalah ở 713–719. Các điều chỉnh khác khôi phục ý chưa chuyển đủ và làm câu dễ đọc thành tiếng.
- Lượt hậu kiểm xác nhận lời tự đính chính ở 602–607, hai mục đích ở 713–719 và hai ý ở 838–840 vẫn rõ sau khi ráp lại. Hai câu ở 600–601 chuyển liền ý và giữ được khoảng nghỉ trong nguồn.

## Mốc thời gian và nhịp đọc

Agent kiểm định thời gian chạy công cụ trong dự án và đối chiếu riêng bảng ánh xạ, các ranh giới giữa phần dịch và các mốc chồng lấn. Kết quả dưới đây áp dụng cho bản SRT cuối.

| Chỉ số | Kết quả |
| --- | --- |
| Độ phủ nguồn | Đủ 958 cue, mỗi cue xuất hiện đúng một lần trong bảng ánh xạ. |
| Bản thuyết minh | 308 cue, từ `00:00:00,900` đến `00:47:21,050`. |
| Mốc đến mili giây | Tất cả mốc đầu và cuối khớp chính xác với biên nhóm trong nguồn. |
| Chồng lấn giữa hai cue liền nhau | 135 cặp, dài nhất 4,460 giây. Đây là hệ quả của các mốc chồng đã có trong nguồn. |
| Khoảng lặng dài được giữ | Giữa cue nguồn 600 và 601, từ `00:30:37,020` đến `00:30:42,260`. |
| Nhịp đọc ước tính | 0 cue vượt 4,5 đơn vị chữ/giây trong cửa sổ của cue hoặc trước khi cue kế tiếp bắt đầu. |

Mốc kết thúc của mục tiếng Việt 107 lấy từ cue nguồn 391. Mốc đó muộn hơn mốc kết thúc của cue 392 đúng 10 mili giây và là mốc kết thúc muộn nhất trong nhóm.

Nhịp đọc được tính từ các đơn vị chữ viết. Cách đọc tên riêng, con số, chỗ lấy hơi và nhịp ngắt câu sẽ ảnh hưởng đến thời lượng bản thu. Nếu đọc ở nhịp gần 4 đơn vị chữ/giây, lưu ý các mục tiếng Việt 91, 161, 180, 199 và 306 khi canh mốc bắt đầu kế tiếp.

```powershell
python tools/verify_timing.py 'Kabbalah #1 In the Beginning.srt' 'Kabbalah #1 In the Beginning.vi.srt' 'cue-map.tsv'
```

SHA-256 của bản tiếng Việt đã kiểm định là `0250da1ffc7497516a67ae0ecf74e3b1f1d6fdeb5de0e39f79124963ea17bf8b`.
