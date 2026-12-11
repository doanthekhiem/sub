# Quy trình phụ đề thuyết minh

Trong dự án này, `dịch file <tên file>` là yêu cầu thực hiện toàn bộ quy trình thuyết minh tiếng Việt cho tệp phụ đề được nêu. Đọc [quy trình](README.md#dùng-lại-cho-bài-khác), [quy tắc thuyết minh](notes/quy-tac-thuyet-minh.md) và [bảng thuật ngữ](notes/thuat-ngu.md), rồi thực hiện các bước dịch, ráp và kiểm định khi đã xác định được tệp nguồn.

Giao các đoạn liên tiếp cho những agent dịch theo [vai trò biên dịch](agents/bien-dich.md). Sau khi ráp bài, giao kiểm định cho hai agent độc lập với các agent đã dịch và với nhau. Dùng [vai trò kiểm định ngôn ngữ](agents/kiem-dinh-ngon-ngu.md) và [vai trò kiểm định thời gian](agents/kiem-dinh-thoi-gian.md).

Người điều phối thống nhất thuật ngữ, áp dụng các sửa đổi có căn cứ, kiểm định lại bản cuối và ghi lại kết quả. Giữ tệp nguồn để đối chiếu.

Xuất một dòng lời thoại, tối đa một câu mỗi mục. Kiểm tra cả mốc kỹ thuật và vị trí của lời. Đối chiếu từng mục Việt với chữ Anh tương ứng, kể cả phần cuối mục trước và phần đầu mục sau. So trực tiếp các mốc đầu bài. Khi ranh giới lời nằm giữa một mục nguồn, xử lý theo quy tắc thuyết minh và nghe âm thanh gốc nếu có.

Đọc liền qua các mục để giữ giọng giảng trực tiếp. Giữ từ nối, lời nhấn, câu hỏi, lời xác nhận ngắn, tiếng đệm có vai trò trong nhịp nói và phần lặp có chủ ý. Với chuỗi lặp liền nhau cùng chức năng, dùng một cụm tiếng Việt tự nhiên ở đúng vị trí. Kiểm định cả phần bị lược trong những mục đã có lời dịch.

Bàn giao tệp `translations/<tên bài>.vi.srt` và `translations/<tên bài>.cue-map.tsv`. Nếu dùng nguồn đã căn, đặt tệp ấy cùng bảng đối chiếu nguồn gốc trong `translations/`. Lưu ghi chú kiểm định, các quyết định biên tập và bản nháp TikTok trong `notes/`. Bản nháp gồm tiêu đề dịch, tiêu đề đăng, mô tả và hashtag theo [mẫu của bài Kabbalah #1](README.md#nội-dung-đăng-tiktok). Cập nhật [bảng thuật ngữ](notes/thuat-ngu.md) khi có cách gọi mới cần dùng lại.
