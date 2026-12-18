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

## Cập nhật Version 9 (chạy lại sau khi sửa Neo4j, kiểm tra 17:34-17:43 18/12/2026)

- Version 9, Private, GPU T4 x2, bắt đầu 16:53:52 18/12/2026 (+07), chạy 24 phút 21 giây
  ("1461.4 second run - successful"), Output 36 file, `pai-p1-results.tgz` 148,58 kB.
- W&B run: https://wandb.ai/24022750-vietnamnet/personalai-2.0/runs/6wtx9pzh
  (số đọc từ log Kaggle/summary.json; giao diện W&B vẫn chưa đăng nhập được,
  chuyển hướng forge.coreweave.com trả 404 khi chưa đăng nhập).
- Memorize: 20 tài liệu, 8,62 phút, 2,319 tài liệu/phút, exit 0
  (dòng tóm tắt W&B trong log: 2,335 tài liệu/phút).
- QA: 20 câu, n_ok 20, n_error 0, EM 2/20, contains_gold 8/20,
  độ trễ trung bình 16,1 giây/câu, max 31,1 giây. summary.json không công bố
  p50/p95/min/tổng chính xác; độ trễ từng câu làm tròn (giây):
  20, 17, 31, 11, 13, 24, 11, 11, 14, 14, 21, 26, 24, 18, 12, 10, 14, 9, 13, 11.
- RAM: đầu lượt 1,85/31,35 GB, VRAM 0,0 GB; cuối lượt RAM 6,77/31,35 GB,
  VRAM không có số trong đoạn log đọc được. Chưa tách được RAM/VRAM riêng
  Memorize so với QA ở lượt này.
- Driver Neo4j có mặt ("OK neo4j driver 6.4.1"), log không còn
  "GraphRetriever"/"fallback"/"in-memory". Còn một Traceback không làm hỏng lượt:
  `AttributeError: 'Neo4jGraphConnector' object has no attribute 'execute_query'`
  ở nhánh kiểm tra/đếm nút đồ thị; chưa rõ có ảnh hưởng truy hồi QA ngoài
  cell kiểm tra hay không, nên chưa coi chất lượng QA là sạch hoàn toàn.
- Lỗi log W&B: cảnh báo step không tăng đơn điệu ở QA step 0-16
  ("Tried to log to step 0 that is less than the current step 17"),
  bản tải cuối ghi "uploading history steps 17-19"; lịch sử từng câu QA 0-16
  trên W&B nhiều khả năng đã bị rớt, số tổng vẫn có trong summary.
- Nhiều đáp án là `<|NotEnoughtInfo|>`; đáp án đúng mẫu: câu 3 "No" (gold "no"),
  câu 6 "Eenasul Fateh" khớp gold. EM tăng 0/20 (V8) lên 2/20 (V9) nhưng
  không quy riêng cho thay đổi driver nếu chưa đối chiếu toàn bộ log hai lượt.

### Ước tính P2 suy từ V9

- QA 100 câu: 100 x 16,1 giây = khoảng 26,8 phút.
- Memorize: khoảng 43,1 phút cho mỗi 100 tài liệu (2,319 tài liệu/phút).
- Setup/đóng gói suy ra: tổng 24,4 phút trừ Memorize 8,62 phút và QA khoảng
  5,4 phút còn khoảng 10,4 phút.
- Chưa khởi động P2; chờ chốt nền tảng và phạm vi đồ thị, và đăng nhập
  W&B/CoreWeave để kiểm chứng run + hoàn thiện report riêng tư.
