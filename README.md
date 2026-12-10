# Kabbalah #1 — Thuở ban đầu

Bản thuyết minh tiếng Việt cho bài giảng **Kabbalah #1: In the Beginning** của Predictive History, dài 47 phút 21 giây. Lời dịch dùng «tôi – các bạn» và giữ các từ nối, lời nhấn, câu hỏi và phần lặp có chủ ý để đọc liền theo nhịp giảng. [Video bài giảng](https://www.youtube.com/watch?v=BsdK3BekJZs)

## Tệp trong dự án

| Tệp | Mục đích |
| --- | --- |
| [Bản thuyết minh tiếng Việt](Kabbalah%20%231%20In%20the%20Beginning.vi.srt) | Tệp SRT UTF-8 để thu âm hoặc nhập vào trình dựng. |
| [Phụ đề tiếng Anh](Kabbalah%20%231%20In%20the%20Beginning.srt) | Tệp nguồn do người dùng cung cấp. |
| [Bảng ánh xạ cue](cue-map.tsv) | Tra cue tiếng Anh tương ứng với mục tiếng Việt. Ô `output_cue` rỗng chỉ nhóm đã lược. |
| [Bảng thuật ngữ và cách đọc](notes/thuat-ngu.md) | Thống nhất cách gọi khi thu âm và khi dịch bài tiếp theo. |
| [Ghi chú biên tập](notes/quyet-dinh.md) | Chỗ bản chép khác nhau và các quyết định khi ráp lời. |
| [Biên bản kiểm định](notes/kiem-dinh.md) | Kết quả kiểm định độc lập về ngôn ngữ và mốc thời gian. |
| [Hướng dẫn các agent](AGENTS.md) | Giao việc dịch, rà ngôn ngữ và kiểm định mốc. |

## Dùng bản thuyết minh

Mỗi mục có một dòng lời thoại, tối đa một câu. Hai lời chào đầu dùng đúng các cặp mốc của mục 1 và 2 trong SRT tiếng Anh. Với các mẩu liền nhau được gộp để thành một câu, mốc bắt đầu lấy từ mục đầu và mốc kết thúc lấy từ mục kết thúc muộn nhất trong nhóm.

Nguồn có nhiều mục chồng thời gian. Khi dựng một giọng đọc, có thể bám mốc bắt đầu và dùng khoảng đến mục kế tiếp để thử nhịp trước khi thu. Các con số nhịp đọc trong biên bản là ước lượng dựa trên chữ viết.

## Dùng lại cho bài khác

Đặt tệp nguồn trong dự án và yêu cầu `dịch file <tên file>`. Quy ước này áp dụng toàn bộ hướng dẫn tại [AGENTS.md](AGENTS.md), từ biên dịch đến kiểm định và chuẩn bị nội dung đăng TikTok.

1. Chia SRT nguồn theo đoạn giảng. Giao các đoạn liên tiếp cho agent biên dịch và thống nhất thuật ngữ trước khi ráp.
2. Lưu bản thảo từng đoạn dưới dạng TSV UTF-8, mỗi dòng chứa ba cột `cue đầu`, `cue cuối` và `lời thoại`. Mỗi nhóm có tối đa một câu. Kể cả dòng lược lời đệm vẫn có đủ hai dấu tab. Các bản thảo phải bao phủ mọi cue nguồn đúng một lần.
3. Chạy trình ráp với các bản thảo theo đúng thứ tự. Giao hai lượt kiểm định độc lập, cập nhật những chỗ cần sửa rồi kiểm tra lại đầu ra.

```powershell
python tools/build_srt.py 'bai-moi.srt' 'bai-moi.vi.srt' 'bai-moi.cue-map.tsv' 'dau.tsv' 'giua.tsv' 'cuoi.tsv'
python tools/verify_timing.py 'bai-moi.srt' 'bai-moi.vi.srt' 'bai-moi.cue-map.tsv' --dubbing
```

Để kiểm tra riêng tệp của bài này, chạy lệnh sau từ thư mục dự án.

```powershell
python tools/verify_timing.py 'Kabbalah #1 In the Beginning.srt' 'Kabbalah #1 In the Beginning.vi.srt' 'cue-map.tsv' --dubbing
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
