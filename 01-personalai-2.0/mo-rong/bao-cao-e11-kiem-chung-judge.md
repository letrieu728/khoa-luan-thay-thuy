# E1.1 Kiểm chứng judge

Ngày chạy: 21/12/2026. Nơi chạy: Modal T4, Qwen2.5-7B-Instruct 4-bit NF4,
temperature 0, lô 16, timeout cứng 45 phút. Dữ liệu: 300 đáp án P2, P3a, P3b.
Hai thứ tự prompt: A gold trước model sau như lượt gốc, B model trước gold sau.
Khác lượt gốc: chat template và 4-bit thay Ollama, ghi rõ khi so.

| Cấu hình | Judge gốc | A | B | Đổi phán quyết A-B |
| --- | --- | --- | --- | --- |
| P2 plan on BS+NR | 61/100 | 69/100 | 75/100 | 12/100 |
| P3a plan off BS+NR | 57/100 | 62/100 | 71/100 | 15/100 |
| P3b plan on BS+WC | 59/100 | 64/100 | 73/100 | 15/100 |
| Tổng | 177/300 | 195/300 | 219/300 | 42/300 = 14,0% |

- Đồng thuận A-B 258/300 = 86,0%, Cohen kappa 0,675.
- Đồng thuận A với judge gốc 278/300 = 92,7%, kappa 0,845.
- Đồng thuận B với judge gốc 246/300 = 82,0%, kappa 0,608.
- Thứ tự B cho điểm cao hơn A 24/300 = 8,0 điểm phần trăm. Judge nhạy
  thứ tự prompt, không dùng làm thang chính đơn độc.
- Thang chính từ E1.4: contains_gold kèm chấm tay mẫu, judge báo phụ
  kèm thứ tự prompt cố định A.
- Chấm tay trước: 67 ca judge và contains_gold bất đồng, judge đúng
  26/67 = 38,8%. Đếm lại từ `../du-lieu/` của P2, P3a, P3b
  (`qa_results.jsonl`, `judge_results.jsonl`): contains_gold chuẩn hóa cả
  đáp án và đáp án vàng bằng hàm đầy đủ ở đầu báo cáo Bài 1 (NFKD, hạ chữ
  thường, thay ký tự ngoài `a-z`, `0-9` và khoảng trắng bằng khoảng trắng,
  gộp khoảng trắng, bỏ `a`/`an`/`the`; đáp án vàng sau chuẩn hóa phải
  không rỗng) rồi kiểm tra chuỗi con cho
  69 ca (chỉ hạ chữ thường, không bỏ dấu câu, cho 70 ca vì câu 54 P3b
  khác một dấu phẩy trước "and"), loại câu 59 P3a đáp án `None` còn
  68 ca như số cũ, loại tiếp câu
  33 P2 đáp án `<|NotEnoughtInfo|>` còn 67 ca; cả hai câu judge chấm WRONG
  và đáp án thật đều sai. Kappa A-B và tỉ lệ đổi phán quyết không dùng nhãn
  contains_gold nên không đổi. Bảng phán quyết tay từng câu của 67 ca này
  không còn trong bản local lẫn repo, chỉ còn số tổng 26/67, 23 dương tính
  giả, 18 âm tính giả và điểm chấm tay toàn lượt 59/56/57 ở báo cáo Bài 1
  mục 13.2, không đối chiếu lại được từng câu từ repo; tập bất đồng vẫn
  đếm lại được từ `qa_results.jsonl` và `judge_results.jsonl` trong
  `../du-lieu/`.

Chi phí Modal: metered cost tháng 12 từ 17,83 lên 17,96 USD sau hai
phiên E1.1 (tăng khoảng 0,13 USD), tín dụng đã trừ tăng từ 16,76 lên
16,83 USD (tăng 0,07 USD), tín dụng còn lại 30 - 16,83 = 13,17 USD,
billed 0,00 USD. Trần phiên này 10 USD tín dụng. Ngân sách workspace đặt trên
dashboard Modal, chưa đặt được qua CLI.
Thời gian hàm 2,5 phút, VRAM đỉnh 6,42 GB. W&B chưa gắn secret trên
Modal, log bước lưu trong run.log, chưa có panel W&B cho E1.1.
