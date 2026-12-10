# Quy trình phụ đề thuyết minh

Trong dự án này, `dịch file <tên file>` là yêu cầu thực hiện toàn bộ quy trình thuyết minh tiếng Việt cho tệp phụ đề được nêu. Đọc [quy trình](README.md#dùng-lại-cho-bài-khác) và [bảng thuật ngữ](notes/thuat-ngu.md), rồi thực hiện các bước dịch, ráp và kiểm định khi đã xác định được tệp nguồn.

Giao các đoạn liên tiếp cho những agent dịch theo [vai trò biên dịch](agents/bien-dich.md). Sau khi ráp bài, giao kiểm định cho hai agent độc lập với các agent đã dịch và với nhau. Dùng [vai trò kiểm định ngôn ngữ](agents/kiem-dinh-ngon-ngu.md) và [vai trò kiểm định thời gian](agents/kiem-dinh-thoi-gian.md).

Người điều phối thống nhất thuật ngữ, áp dụng các sửa đổi có căn cứ, kiểm định lại bản cuối và ghi lại kết quả. Giữ tệp nguồn để đối chiếu.

Xuất một dòng lời thoại, tối đa một câu mỗi mục. Tách ở ranh giới lời nói và mốc có trong nguồn khi một nhóm chứa nhiều câu. So từng mốc đầu bài trực tiếp với mục nguồn trước khi bàn giao.

Đọc liền qua các mục để giữ giọng giảng trực tiếp. Giữ từ nối, từ nhấn, lời dẫn câu hỏi và phần lặp có chủ ý, kể cả khi chúng đứng đầu câu. Chỉ lược tiếng đệm và lời vấp không mang chức năng.

Bàn giao tệp `<tên bài>.vi.srt`, bảng ánh xạ và ghi chú kiểm định của bài. Ghi các quyết định biên tập và thuật ngữ mới để dùng lại. Lưu bản nháp TikTok gồm tiêu đề dịch, tiêu đề đăng, mô tả và hashtag theo [mẫu của bài Kabbalah #1](README.md#nội-dung-đăng-tiktok).
