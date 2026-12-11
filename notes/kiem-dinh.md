# Biên bản kiểm định

## Đối chiếu lời thoại

Bản đầu gộp hai câu chào và câu giới thiệu Kabbalah vào chung một mục. Khi nhập vào phần mềm chỉ đọc dòng đầu mỗi mục, cách xuống dòng của bản ấy có thể làm mất phần sau. Bản sửa dùng một dòng lời, tối đa một câu mỗi mục, và đưa hai lời chào về đúng hai cặp mốc đầu của bản tiếng Anh.

Hai agent rà chéo lại phần giữa và cuối, đồng thời người điều phối rà phần mở đầu. Agent kiểm định ngôn ngữ đối chiếu riêng các mục với SRT tiếng Anh, kiểm kỹ phút đầu, rà các nhóm lược và các câu có nguy cơ hụt ý. Những chỗ khôi phục gồm lý do dự báo ở đầu bài, lời nhấn về học thuyết Darwin, các lần nhắc khái niệm trong phần Kant và lời tự đính chính ở phần cuối. [Phụ đề video để đối chiếu](https://www.youtube.com/watch?v=BsdK3BekJZs) · [Bản chép bài giảng](https://predictivehistory.com/kabbalah-1-in-the-beginning/)

Lượt sửa giọng nói cập nhật lời ở 382 mục. Agent ngôn ngữ rà lại cả 488 nhóm, tập trung vào chức năng của từ nối và từ nhấn. Chẳng hạn, «Và đó là lý do» nối ví dụ trước với việc phân tích động cơ ở mục nguồn 13–15. «Dĩ nhiên» ở 181–183 giữ lời nhấn của giảng viên, còn «À, tôi nói lại» ở 606–607 giữ nhịp tự đính chính. Hai chỗ dễ làm yếu nghĩa về việc đưa Kabbalah vào thực tế và ảnh hưởng của các tư tưởng ấy đã được sửa theo lượt rà.

| Mục tiếng Việt | Mốc bắt đầu | Mốc kết thúc | Lời thuyết minh |
| --- | --- | --- | --- |
| 1 | `00:00:00,900` | `00:00:04,960` | Mừng các bạn trở lại lớp. |
| 2 | `00:00:03,730` | `00:00:07,290` | Chào buổi sáng, các bạn. |

## Mốc thời gian và nhịp đọc

Agent kiểm định thời gian đối chiếu riêng hai SRT và bảng ánh xạ. FFprobe cũng nhận đủ toàn bộ các mục dưới dạng SubRip.

| Chỉ số | Kết quả |
| --- | --- |
| Độ phủ nguồn | Đủ 958 mục nguồn trong bảng ánh xạ, trong đó 22 mục chỉ có từ đệm hoặc dấu câu được lược lời. |
| Bản thuyết minh | 467 mục, từ `00:00:00,900` đến `00:47:21,050`. |
| Độ dài lời | Mỗi mục một dòng, một câu. Mục dài nhất có 151 ký tự, so với 230 ký tự ở bản đầu. |
| Mốc đến mili giây | Tất cả mốc đầu và cuối khớp chính xác với biên nhóm trong nguồn. |
| So với bản trước khi sửa giọng nói | Số thứ tự và cả hai mốc của từng mục trùng chính xác với commit `8de9df1`. |
| Chồng lấn giữa hai mục liền nhau | 268 cặp do dùng các biên gốc, dài nhất 4,710 giây. Hai lời chào đầu cũng chồng thời gian trong SRT tiếng Anh. |
| Khoảng lặng dài được giữ | Giữa cue nguồn 600 và 601, từ `00:30:37,020` đến `00:30:42,260`. |
| Nhịp đọc ước tính | 0 mục vượt 4,5 đơn vị chữ/giây khi dùng toàn bộ thời lượng. Nếu phải đọc xong trước mốc bắt đầu của mục kế tiếp, 33 mục vượt ngưỡng này. |

Các mục tiếng Việt 171 và 344 lấy mốc kết thúc từ mục nguồn 391 và 729 tương ứng. Trong mỗi nhóm, mục đứng trước có mốc kết thúc muộn hơn mục đứng sau 10 mili giây. Nhịp đọc được ước tính từ chữ viết. Cách đọc tên riêng, con số và nhịp ngắt câu sẽ ảnh hưởng đến thời lượng bản thu.

```powershell
py -3 tools/verify_timing.py 'Kabbalah #1 In the Beginning.srt' 'translations/Kabbalah #1 In the Beginning.vi.srt' 'translations/Kabbalah #1 In the Beginning.cue-map.tsv' --dubbing
```

SHA-256 của bản tiếng Việt đã kiểm định là `48946d30b91958c672b9156242c5ab14af27ce08ca9075d7b4dce10b16acaf69`.
