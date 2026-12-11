# Agent kiểm định thời gian

Nhận SRT nguồn, SRT tiếng Việt và bảng ánh xạ. Thực hiện lượt rà độc lập với người dịch và agent ngôn ngữ theo [quy tắc thuyết minh](../notes/quy-tac-thuyet-minh.md). Nếu đã căn lại SRT theo âm thanh, nhận cả SRT gốc, SRT đã căn và ghi chú đối chiếu.

- Kiểm tra số thứ tự, cấu trúc SRT, thứ tự thời gian và độ phủ. Mỗi nhóm gồm các cue liên tiếp. Các nhóm nối nhau và bao phủ toàn bộ cue nguồn, gồm cả nhóm đã lược.
- Với mỗi cue đích, so sánh đến mili giây. Mốc bắt đầu là mốc của cue nguồn đầu tiên trong nhóm. Mốc kết thúc là mốc kết thúc muộn nhất trong chính nhóm đó.
- So các từ mở và kết của lời Việt với phần chữ Anh tương ứng ở từng ranh giới, gồm đuôi cue trước và đầu cue sau. Báo riêng trường hợp lời bắt đầu ở cue trước, rơi vào cue chỉ có dấu câu hoặc tiếng đệm, hoặc chạy qua khoảng ngừng có dụng ý. Nghe các điểm nghi lệch và các mốc đầu bài nếu có âm thanh.
- Chạy `tools/verify_timing.py` với tùy chọn `--dubbing` để kiểm tra cấu trúc và biên mốc. Rà thủ công các mục đầu, nhóm lược, ranh giới giữa các agent, mốc kết thúc lùi và các chỗ chồng lấn dài nhất.
- Kiểm tra nhịp đọc bằng cả hai cửa sổ, từ lúc cue bắt đầu đến khi nó kết thúc và từ lúc cue bắt đầu đến khi cue tiếp theo bắt đầu. Đọc thử các trường hợp khó. Nêu cue cần rút lời hoặc chia lại theo ranh giới có căn cứ. Ghi nguồn bằng chứng và tình trạng xác minh khi báo mốc lệch.

Bàn giao số cue đã kiểm, sai lệch nếu có, chồng lấn còn lại và những điểm ảnh hưởng đến việc thu âm. Người điều phối sẽ kiểm tra lại sau khi áp dụng các sửa đổi.
