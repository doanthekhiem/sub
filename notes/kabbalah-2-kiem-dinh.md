# Kabbalah #2 – Mạng lưới quyền lực

Nguồn gốc gồm 930 mục, có mốc đến `00:42:02,320`. Bản thuyết minh giữ giọng «tôi – các bạn» của giảng viên và giữ các dấu hiệu phân biệt lời đồn, giả định, diễn giải và khẳng định trong bài. [Video gốc](https://www.youtube.com/watch?v=zUDVdXFEXPw) · [Bản chép Predictive History](https://predictivehistory.com/kabbalah-2-web-of-power/)

## Đối chiếu mốc và độ phủ

| Kiểm tra | Kết quả |
| --- | --- |
| Nguồn gốc | Đủ 930 mục được truy ngược qua bảng vị trí ký tự. |
| Nguồn đã căn | 396 mục. Phần chữ tiếng Anh được chia lại theo ranh giới lời. |
| Bản Việt | 393 mục, từ `00:00:00,450` đến `00:42:01,007`. Mỗi mục có một dòng, tối đa một câu. |
| Mốc kỹ thuật | Khớp đến mili giây với nguồn đã căn. FFprobe đọc đủ 393 mục SubRip. |
| Chồng mốc | 0 cặp. |
| Nhịp đọc theo chữ viết | Hai mục vượt 4,5 đơn vị chữ/giây. Mục Việt 337 ở `00:36:17,260` có 0,440 giây. Mục Việt 390 ở `00:41:46,900` có 0,340 giây. Cả hai là lượt «Rõ chứ?» riêng. Cần thử hai nhịp này khi thu. |
| Nhóm không có lời đọc | Nguồn gốc 91 và 599 là tiếng khụt khịt, 276 là tiếng ho. |

Hai lượt kiểm định độc lập rà ngôn ngữ và thời gian. Lượt rà ngôn ngữ đối chiếu từng nhóm của bản ráp đầu, gồm cả lời xác nhận trong nhóm có bản dịch. Lượt rà thời gian đối chiếu hai SRT, hai bảng ánh xạ và một số đoạn âm thanh cắt ngắn. Sau các lượt sửa, người điều phối chạy lại kiểm tra cấu trúc, độ phủ và nhịp đọc.

### Mốc đầu bài

| Mục Việt | Mốc bắt đầu | Lời |
| --- | --- | --- |
| 1 | `00:00:00,450` | Chào buổi sáng. |
| 2 | `00:00:01,530` | Mừng cả lớp trở lại. |
| 3 | `00:00:02,720` | À, vậy ta tiếp tục bàn về Kabbalah nhé. |

Mục Anh gốc 1 có cả hai lời chào và đầu câu chuyển sang Kabbalah. Mốc lời chào dựa trên nhận dạng từ trong âm thanh gốc và đối chiếu vùng có tiếng. Mục 3 bắt đầu ở nhịp đệm trước *so*, sau khoảng ngừng cuối lời chào. Mục gốc 300–303 được chia tại khoảng dừng sau lời dẫn về truyền thống Do Thái, với vế «Vị Rebbe vẫn còn sống trong mộ» bắt đầu ở `00:13:48,980`. Mục gốc 506 được kiểm bằng clip âm thanh riêng để giữ được câu hỏi ngắn trước lời giải thích về các sứ giả.

### Cách đọc bảng ánh xạ

- [Bảng Việt ↔ nguồn đã căn](../translations/Kabbalah%20%232.cue-map.tsv) nối mục Việt với [SRT nguồn đã căn](../translations/Kabbalah%20%232.aligned.srt).
- [Bảng nguồn đã căn ↔ nguồn gốc](../translations/Kabbalah%20%232.source-map.tsv) ghi mục đầu, mục cuối và vị trí ký tự. Vị trí bắt đầu tính từ 0 và vị trí cuối là biên loại trừ. Trước khi đếm, nội dung mỗi mục gốc được gộp khoảng trắng thành một dòng.
- Cột `onset_basis` ghi căn cứ của mốc đầu. Có 27 mốc nội suy giữa các từ nhận dạng được và 19 mốc giữ theo SRT vì tín hiệu hoặc kết quả nhận dạng chưa đủ rõ. Chẳng hạn, ở mục gốc 255, lời bình tiếng Anh nằm cùng đoạn clip tiếng Hebrew nên giữ mốc gốc. Cột `spoken_end_ms` ghi ước lượng điểm cuối lời nguồn trước khi tính cửa sổ đọc tiếng Việt. Các mốc này được đối chiếu bằng nhận dạng từ và các đoạn âm thanh chọn lọc. Nhịp tiếng Việt là ước lượng trên chữ viết và chưa có bản thu thử.

## Quyết định biên tập

| Mục Anh gốc | Xử lý |
| --- | --- |
| 33, 92, 158, 317–322 | Đối chiếu bản chép để sửa các dạng nhận nhầm thành *Kabbalistic*, *Chabad-Lubavitch*, *Volodymyr Zelensky* và *Howard Lutnick*. |
| 213 | Tên Fred Trump được nói hai lần. Giữ lần giới thiệu trong câu trước và đặt câu giải thích Fred là cha Donald Trump đúng mốc của lần nhắc thứ hai, `00:09:41,320`. |
| 252–280 | Giữ quan hệ nhượng bộ ở đoạn nói bằng tiếng Hebrew. Chỉnh câu chỉ Miriam đang xuất hiện trong hình và giữ việc Sheldon đến xin ban phước trước hôn lễ. |
| 347–348, 359–364 | Dùng «thượng nghị sĩ bang Washington» theo hồ sơ Quốc hội Mỹ. Đoạn Jackson–Vanik giữ cách diễn giải của giảng viên. Hồ sơ lập pháp mô tả tu chính án theo quan hệ giữa điều kiện thương mại và quyền di cư. [Hồ sơ Quốc hội](https://www.govinfo.gov/content/pkg/GPO-CDOC-108hdoc222/pdf/GPO-CDOC-108hdoc222-4-10.pdf#page=3) · [Hồ sơ Jackson–Vanik](https://guides.lib.uw.edu/research/henry_jackson/legislative_record) |
| 373–394, 458–463, 799–808 | Giữ lời nhắc đây là lời đồn hoặc cách diễn giải của giảng viên, kể cả khi phần tương ứng đứng riêng thành một mục đọc. |
| 564, 597–601, 618–631, 780–784 | Chuẩn hóa tên Meir Stambler, Shmully Hecht, Benny Shabtai, hội Shabtai, Pete Hegseth, Hirschy Zarchi, Jon Voight, Bari Weiss và Chabad-Lubavitch. [Bản chép Predictive History](https://predictivehistory.com/kabbalah-2-web-of-power/) · [Harvard Chaplains](https://chaplains.harvard.edu/people/rabbi-hirschy-zarchi) |
| 675–676, 733–734 | Gom phần mở câu bị vấp với phần lời hoàn chỉnh để đọc một câu tự nhiên. |
| 334, 380, 414, 497, 821, 881, 906 | Chuyển câu xác nhận quá ngắn thành đuôi «rõ chứ?» hoặc «thấy chứ?» của câu liền trước. Ở mục gốc 881, giữ nhịp ngắt trước đuôi hỏi nếu đọc theo hình. Mục 910 có hai tiếng xác nhận liền nhau được chuyển theo một nhịp. |
| 711–714, 818–820 | Giữ phạm vi dữ liệu khoảng năm mươi triệu người dùng trong câu về Cambridge Analytica. Dùng lời dẫn «Nói nôm na theo cách tôi dùng ở đây» cho ví von của giảng viên về giấy ủy quyền. |
| 804, 838–852 | Dùng 1991 theo lời tự sửa và bản chép đối chiếu. Giữ thứ tự chơi chữ từ số nhà 9 và 11 sang vụ 11 tháng 9. |

Các thuật ngữ dùng lại được ghi trong [bảng thuật ngữ](thuat-ngu.md). [Bản nháp TikTok](kabbalah-2-tiktok.md) dùng tiêu đề gốc đã xác nhận và giới thiệu các mối liên hệ dưới dạng cách diễn giải của giảng viên.

```powershell
py -3 tools/verify_timing.py 'translations/Kabbalah #2.aligned.srt' 'translations/Kabbalah #2.vi.srt' 'translations/Kabbalah #2.cue-map.tsv' --dubbing
```

SHA-256 của bản Việt là `3db82c3211d187324ea77e4e4c3547aa9932572cabee54a9141c19d496fed18a`.
