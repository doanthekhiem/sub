# Kabbalah — Thuyết minh tiếng Việt

Bản thuyết minh tiếng Việt cho loạt bài Kabbalah của Predictive History. Lời dịch dùng «tôi – các bạn» và giữ các từ nối, lời nhấn, câu hỏi và phần lặp có chủ ý để đọc liền theo nhịp giảng.

| Bài | SRT tiếng Việt | Nguồn và ánh xạ | Ghi chú |
| --- | --- | --- | --- |
| #1 – Thuở ban đầu | [Bản Việt](translations/Kabbalah%20%231%20In%20the%20Beginning.vi.srt) | [SRT gốc](Kabbalah%20%231%20In%20the%20Beginning.srt) · [Ánh xạ](translations/Kabbalah%20%231%20In%20the%20Beginning.cue-map.tsv) | [Kiểm định](notes/kiem-dinh.md) · [Biên tập](notes/quyet-dinh.md) · [Video](https://www.youtube.com/watch?v=BsdK3BekJZs) |
| #2 – Mạng lưới quyền lực | [Bản Việt](translations/Kabbalah%20%232.vi.srt) | [SRT gốc](Kabbalah%20%232.srt) · [Nguồn đã căn](translations/Kabbalah%20%232.aligned.srt) · [Ánh xạ](translations/Kabbalah%20%232.cue-map.tsv) · [Đối chiếu nguồn gốc](translations/Kabbalah%20%232.source-map.tsv) | [Kiểm định và biên tập](notes/kabbalah-2-kiem-dinh.md) · [TikTok](notes/kabbalah-2-tiktok.md) · [Video](https://www.youtube.com/watch?v=zUDVdXFEXPw) |

## Tệp trong dự án

| Tệp | Mục đích |
| --- | --- |
| [translations/](translations/) | Tệp SRT tiếng Việt để thu âm, bảng ánh xạ và SRT nguồn đã căn nếu có. Ô `output_cue` rỗng chỉ nhóm đã lược. |
| [Bảng thuật ngữ và cách đọc](notes/thuat-ngu.md) | Thống nhất cách gọi khi thu âm và khi dịch bài tiếp theo. |
| [Quy tắc thuyết minh](notes/quy-tac-thuyet-minh.md) | Giữ đúng vị trí lời, câu ngắn có chức năng và nhịp đọc tiếng Việt. |
| [Hướng dẫn các agent](AGENTS.md) | Giao việc dịch, rà ngôn ngữ và kiểm định mốc. |

## Dùng bản thuyết minh

Mỗi mục có một dòng lời thoại, tối đa một câu. Với các mẩu liền nhau được gộp để thành một câu, mốc bắt đầu lấy từ mục đầu và mốc kết thúc lấy từ mục kết thúc muộn nhất trong nhóm. Khi có SRT nguồn đã căn, bảng đối chiếu nguồn gốc ghi lại các nhóm chữ và căn cứ sửa mốc.

Khi dựng một giọng đọc, có thể bám mốc bắt đầu và dùng khoảng đến mục kế tiếp để thử nhịp trước khi thu. Các con số nhịp đọc trong biên bản là ước lượng dựa trên chữ viết.

## Dùng lại cho bài khác

Đặt tệp SRT gốc ở thư mục dự án và yêu cầu `dịch file <tên file>`. Bản dịch và bảng ánh xạ được lưu trong `translations/`. Git bỏ qua các tệp video. Quy ước này áp dụng toàn bộ hướng dẫn tại [AGENTS.md](AGENTS.md), từ biên dịch đến kiểm định và chuẩn bị nội dung đăng TikTok.

1. Đọc [quy tắc thuyết minh](notes/quy-tac-thuyet-minh.md), chia SRT theo đoạn giảng và giao các đoạn liên tiếp cho agent biên dịch. Thống nhất thuật ngữ và xử lý các điểm cắt qua lời nói trước khi ráp.
2. Lưu bản thảo từng đoạn dưới dạng TSV UTF-8, mỗi dòng chứa ba cột `cue đầu`, `cue cuối` và `lời thoại`. Mỗi nhóm có tối đa một câu. Dòng lược vẫn có đủ hai dấu tab. Các bản thảo phải bao phủ mọi cue của SRT dùng để ráp đúng một lần. Nếu phải căn lại mốc theo âm thanh, dùng SRT đã căn cho cả hai lệnh và lưu SRT gốc để đối chiếu.
3. Chạy trình ráp theo đúng thứ tự. Giao hai lượt kiểm định độc lập để kiểm tra vị trí lời và biên mốc, câu hỏi và lời xác nhận, phần bị lược hoặc gộp, và nhịp đọc. Sửa các phát hiện có căn cứ, đọc thử các đoạn khó và kiểm tra lại đầu ra.

```powershell
py -3 tools/build_srt.py 'bai-moi.srt' 'translations/bai-moi.vi.srt' 'translations/bai-moi.cue-map.tsv' 'dau.tsv' 'giua.tsv' 'cuoi.tsv'
py -3 tools/verify_timing.py 'bai-moi.srt' 'translations/bai-moi.vi.srt' 'translations/bai-moi.cue-map.tsv' --dubbing
```

Để kiểm tra hai bài hiện có, chạy từ thư mục dự án.

```powershell
py -3 tools/verify_timing.py 'Kabbalah #1 In the Beginning.srt' 'translations/Kabbalah #1 In the Beginning.vi.srt' 'translations/Kabbalah #1 In the Beginning.cue-map.tsv' --dubbing
py -3 tools/verify_timing.py 'translations/Kabbalah #2.aligned.srt' 'translations/Kabbalah #2.vi.srt' 'translations/Kabbalah #2.cue-map.tsv' --dubbing
```

Hai công cụ dùng thư viện chuẩn của Python 3.10 trở lên. Dự án được quản lý bằng Git trên máy với nhánh `main`.

## Nội dung đăng TikTok

### Tiêu đề dịch

Kabbalah #1 – Thuở ban đầu

### Tiêu đề đăng

Kabbalah là gì? | Tập 1 – Thuở ban đầu

### Mô tả

Kabbalah là gì, và vì sao bài giảng này lại nhắc đến cả Plato lẫn Kant? Tập mở đầu giới thiệu truyền thống huyền nhiệm Do Thái và đặt ra một câu hỏi về ý thức. Chúng ta nhận biết thực tại như thế nào?

Bản thuyết minh tiếng Việt từ bài giảng của Giáo sư Jiang trên kênh Predictive History.

### Hashtag

#Kabbalah #TrietHoc #YThuc #LichSuDuBao #ThuyetMinhTiengViet
