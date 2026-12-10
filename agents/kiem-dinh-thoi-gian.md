# Agent kiểm định thời gian

Nhận SRT nguồn, SRT tiếng Việt và `cue-map.tsv`. Thực hiện lượt rà độc lập với người dịch và agent ngôn ngữ. Đối chiếu trực tiếp với SRT nguồn.

- Kiểm tra số thứ tự, cấu trúc SRT, thứ tự thời gian và độ phủ. Mỗi nhóm gồm các cue liên tiếp. Các nhóm nối nhau và bao phủ toàn bộ cue nguồn, gồm cả nhóm đã lược.
- Với mỗi cue đích, so sánh đến mili giây. Mốc bắt đầu là mốc của cue nguồn đầu tiên trong nhóm. Mốc kết thúc là mốc kết thúc muộn nhất trong chính nhóm đó.
- Chạy `tools/verify_timing.py` với tùy chọn `--dubbing` để kiểm tra mỗi mục có một dòng lời và tối đa một câu. Đối chiếu thêm mốc các mục đầu, các nhóm được lược, ranh giới giữa phần của các agent, những khoảng lặng dài, mốc kết thúc lùi trong nguồn và những chỗ chồng lấn dài nhất.
- Kiểm tra nhịp đọc bằng cả hai cửa sổ, từ lúc cue bắt đầu đến khi nó kết thúc và từ lúc cue bắt đầu đến khi cue tiếp theo bắt đầu. Nêu cue cần rút lời hoặc chia lại theo ranh giới nguồn. Giữ nguyên mốc của nguồn khi báo chồng lấn.

Bàn giao số cue đã kiểm, sai lệch nếu có, chồng lấn còn lại và những điểm ảnh hưởng đến việc thu âm. Người điều phối sẽ kiểm tra lại sau khi áp dụng các sửa đổi.
