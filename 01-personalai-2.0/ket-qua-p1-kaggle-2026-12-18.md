# PersonalAI 2.0 - Kết quả P1 trên Kaggle (18/12/2026)

## Lượt chạy

- Notebook: https://www.kaggle.com/code/letrieuzzzz/personalai-p1 - Version 8, Private, GPU T4 x2.
- Bắt đầu 15:56:22 18/12/2026 (+07), chạy 22 phút 58 giây, trạng thái Succeeded ("1377.8 second run - successful").
- Weights & Biases run: https://wandb.ai/24022750-vietnamnet/personalai-2.0/runs/i5v6ly7q
  (số dưới đây đọc từ log Kaggle, gồm dòng tóm tắt W&B in trong log; giao diện W&B
  chưa kiểm chứng trực tiếp được vì trình duyệt chưa đăng nhập CoreWeave/W&B).
- Output Kaggle: 36 file, `pai-p1-results.tgz` 148,1 kB.

## Số đo thật

### Dựng đồ thị (Memorize)

- Tóm tắt cuối notebook: 20 tài liệu, 7,89 phút, 2,536 tài liệu/phút, exit 0.
- Dòng tóm tắt W&B trong log: `memorize/docs_done 18`, `memorize/docs_per_min 2,388`,
  `memorize/elapsed_s 497,95`, RAM 6,357 GB, VRAM 0,0 GB.
- Hai cách đếm lệch nhau (20 so với 18 tài liệu; 2,536 so với 2,388 tài liệu/phút):
  ghi cả hai, chưa rõ nguyên nhân, cần đối chiếu khi mở được W&B/output chi tiết.

### Hỏi đáp (QA)

- 20 câu, EM 0/20 (`qa/em 0`, `summary/em_count 0`).
- Độ trễ: trung bình 18,93 giây/câu; p50 13,62; p95 33,09; min 9,14; max 40,28;
  tổng 378,7 giây. RAM 13,558 GB, VRAM 15,0 GB, `qa/model_loaded 1`.

## Hạn chế quan trọng của lượt này

EM 0/20 không nên đọc như điểm chất lượng của hệ đầy đủ. Trong log, ở 1145,2 giây,
`neo4j_connector.py` lỗi `ModuleNotFoundError: No module named 'neo4j'`, hệ chuyển sang
in-memory fallback, rồi `GraphRetriever` lỗi
`AttributeError: 'GraphRetriever' object has no attribute 'execute_query'`.
Lượt chạy vẫn hoàn tất nhờ fallback, nhưng nhánh truy hồi đồ thị qua Neo4j không chạy
đúng như thiết kế. Trước khi dùng số QA cho báo cáo, cần sửa cài đặt driver `neo4j`
(hoặc nhánh fallback) và chạy lại, hoặc ghi rõ đây là kết quả degraded/fallback.

## Ước tính thời gian P2 suy từ số đo P1

P2 dự kiến 100 câu HotpotQA (chưa khởi động, chờ chốt nền tảng và phạm vi đồ thị):

- QA 100 câu: 100 x 18,93 giây = khoảng 31,6 phút (chưa tính dao động p95 33,09 giây/câu).
- Memorize: khoảng 39-42 phút cho mỗi 100 tài liệu, theo 2,388-2,536 tài liệu/phút.
  Tổng thời gian P2 phụ thuộc số tài liệu phải nạp cho 100 câu.
- Chi phí khởi động/cài đặt suy từ lượt này: tổng 23,0 phút trừ Memorize 7,89 phút và
  QA 6,31 phút còn khoảng 8,8 phút cho setup và đóng gói.

## Việc còn lại

1. Đăng nhập W&B/CoreWeave để kiểm chứng run `i5v6ly7q` trực tiếp và hoàn thiện report
   riêng tư "PersonalAI 2.0 - P1" theo thứ tự dựng đồ thị - độ trễ - chất lượng - hệ thống.
   Biểu đồ chỉ lấy từ log thật trên W&B, không vẽ lại.
2. Quyết định sửa driver `neo4j`/fallback rồi chạy lại P1 để có EM đáng tin, hay ghi
   nhận lượt này là degraded và đi tiếp.
3. Không khởi động P2 khi chưa chốt nền tảng và phạm vi đồ thị.
