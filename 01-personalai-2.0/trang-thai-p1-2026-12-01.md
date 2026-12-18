# PersonalAI P1 — trạng thái kiểm chứng sáng Tue 01/12/2026

Ngày lập: 2026-12-01 (Asia/Saigon). Mục đích: một trang để Triệu chỉ cần báo
một chữ trạng thái Kaggle, phần còn lại assistant làm theo quy tắc đã chốt
29/11/2026 (lỗi thì tự fix + chạy lại tối đa 3 lần cho cùng một lỗi, báo một
lần khi có số hoặc khi cần quyết định đăng nhập/quota; không gửi gì cho thầy
Thụy).

## Đã kiểm chứng trong run này

- Gmail sáng Tue 01/12/2026 08:47 +07 (lịch `daily-gmail-summary`): 4 thư
  trong ~24 giờ, **không có thông báo Kaggle/GitHub/Vercel/Modal/Google AI
  Studio**, không có thông báo trường/thi. Thư course duy nhất là Yanming
  Zhang 30/11 (đã xử lý). Tức là tới 08:47 Tue 01/12 chưa có mail hoàn
  thành Kaggle cho PersonalAI P1 Version #2 trong hộp thư đã kiểm tra.
  Nguồn: `~/memory/2026-12-01.md` mục "Daily Gmail summary — 2026-12-01
  08:47 +07"; tóm tắt đã giao 08:50 +07 (message
  `assistant-msg-5e0952ce-38d7-b72d-d243-c4f42217f98d`).
- Lịch theo dõi `personalai-p1-kaggle-monitor` đã tự gỡ sau hạn 12:00
  Mon 30/11/2026 và không còn trong `cron.list` (kiểm chứng ở run trước,
  2026-11-30T23:46Z). Hiện chỉ còn `daily-gmail-summary` (next run
  Wed 02/12/2026 08:47 +07) và `microrts-500ep-watchdog` (10 phút/lần,
  việc khác).
- Notebook local còn nguyên và đúng bản vá:
  `hidden_files/prep-2026-11-28/kaggle-personalai-p1.ipynb`, 17 cell,
  59 KB, sửa lần cuối 29/11/2026 14:31. Hai chỗ `runuser -u opensearch --`
  có mặt (dòng 248 dạng shell và dòng 250 dạng list), không còn lệnh
  `sudo` bị cắt gây lỗi CELL 3 ở Version #1.
- Version #2 xếp hàng từ 21:37 Sun 29/11/2026, dự kiến chạy ~2,5–4 giờ.
  Tới 10:42 Tue 01/12/2026 đã ~37 giờ kể từ lúc xếp hàng mà trạng thái
  vẫn chưa đọc được lần nào kể từ báo cáo 22:40 Sun 29/11/2026. Mọi lượt
  kiểm tra đều bị chặn đăng nhập Kaggle (notebook private, mật khẩu lưu
  bị từ chối 02:31 Mon 30/11, Chrome Windows không vào được từ VM) — đó
  là lỗi của lượt kiểm tra, không phải bằng chứng lượt chạy hỏng.
- Tuần 1 khóa luận: Sat 28/11 – Fri 04/12/2026 (PersonalAI P0+P1).
  Tuần 2: Sat 05/12 – Fri 11/12/2026 (P2+P3 + báo cáo giữa kỳ). File
  HotpotQA cho P2 đã chuẩn bị xong từ 22/11
  (`hidden_files/prep-2026-11-22/hotpotqa-full/`), nên P2 không bị chặn
  bởi dữ liệu; điểm chặn duy nhất của Tuần 1 là số Memorize/QA của P1.
- TKG Tier A đã xong và xác minh 26/11/2026: Hits@1 0,2700 (54/200),
  EM-style 0,2200 (44/200), base Qwen2.5-7B-Instruct 4-bit NF4,
  evaluation-only. Đây là điểm đã đạt của đợt thử nghiệm, giữ nguyên
  trong mọi báo cáo.

## Chỉ cần một chữ từ Triệu

Mở tab Chrome Windows đã đăng nhập Kaggle:
https://www.kaggle.com/code/letrieuzzzz/personalai-p1
rồi báo Version #2 là **Queued / Running / Succeeded / Failed**
(hoặc chia sẻ tab đó để assistant đọc trực tiếp).

## Assistant sẽ làm gì theo từng trường hợp (không báo từng bước)

- **Succeeded:** đọc Memorize (docs/min), QA latency, EM/20, RAM/VRAM từ
  Output, tải tarball về lưu evidence, đối chiếu số, rồi báo một lần
  gồm cả điểm đã đạt và điểm còn thiếu. Không gửi gì cho thầy Thụy.
- **Failed:** đọc log lỗi, tự fix và chạy lại tối đa 3 lần cho cùng một
  lỗi theo quy tắc Triệu đặt 29/11/2026; chỉ báo khi có số xong hoặc
  khi cần quyết định đăng nhập/quota. Notebook local ở trên là bản
  nguồn để vá tiếp.
- **Queued/Running:** sau ~37 giờ, trạng thái này là bất thường so với
  thời gian chạy dự kiến 2,5–4 giờ. Assistant sẽ kiểm tra quota GPU
  Kaggle còn lại và thời gian xếp hàng hiển thị trên trang, rồi đề xuất
  một lựa chọn cụ thể (để yên chờ tiếp hay hủy và chạy lại) để Triệu
  chốt một câu — không tự hủy khi chưa được duyệt.
- **Không đọc được (đăng nhập vẫn chặn):** ghi rõ là lỗi kiểm tra, không
  suy diễn lượt chạy hỏng; Tuần 2 vẫn bắt đầu được với P2 (HotpotQA đã
  sẵn) trong lúc chờ P1, và báo cáo giữa kỳ ghi P1 là "chưa có số,
  đang chờ trạng thái Kaggle" thay vì bịa số.

## Hạn dùng của trang này

Trang này dựa trên Gmail 08:47 Tue 01/12/2026. Sau Tue 01/12/2026
21:30 +07, hoặc khi có mail Kaggle mới / trạng thái mới, phải kiểm tra
lại Gmail và trang Kaggle trước khi dùng tiếp.
