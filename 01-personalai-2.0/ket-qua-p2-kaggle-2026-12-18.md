# PersonalAI 2.0 - Kết quả P2 trên Kaggle (18/12/2026)

## Lượt chạy

- Notebook: https://www.kaggle.com/code/letrieuzzzz/personalai-p2 - Version 2
  ("done_all", Save & Run All), Private, GPU T4 x2.
- Bắt đầu 18:07:10 18/12/2026 (+07), chạy 8249,9 giây (2 giờ 17 phút 30 giây),
  trạng thái Succeeded. Output 159,33 MB, 47 file.
- Weights & Biases run: https://wandb.ai/24022750-vietnamnet/personalai-2.0/runs/36zg8fis
  (run `P2-BS-NR-plan-on`). Số dưới đây đọc từ log Kaggle và summary.json trong
  output, gồm dòng metric W&B in trong log; giao diện W&B chưa kiểm chứng trực
  tiếp được vì trình duyệt chưa đăng nhập CoreWeave/W&B (chuyển hướng
  forge.coreweave.com trả 404 khi chưa đăng nhập). Biểu đồ sinh từ log thật trên
  W&B, chưa đối chiếu trực tiếp trong giao diện.
- Cấu hình: 100 câu đầu HotpotQA, pool 200 tài liệu vàng, medium reasoner
  (`LLM_REASONER_MODEL_SIZE=medium`), plan enhancement bật, truy hồi BS+NR
  (hai mục sau thể hiện ở tên run `P2-BS-NR-plan-on`), chấm EM + contains_gold +
  LLM Judge cục bộ Qwen2.5 7B (`qwen2.5:7b`). Chi phí 0 đồng, không Modal.

## Số đo thật

### Dựng đồ thị (Memorize)

- 200/200 tài liệu, 68,79 phút, 2,907 tài liệu/phút, exit_code 0
  (summary.json: `"docs": 200, "minutes": 68.79, "docs_per_min": 2.907`).
- Dòng metric W&B cuối trong log: `memorize/docs_done 199`,
  `memorize/docs_per_min 2.901` - điểm log W&B cuối trước tài liệu cuối cùng,
  lệch nhỏ so với summary.json, ghi cả hai.

### Hỏi đáp (QA)

- 100/100 câu, `n_ok` 100, `n_error` 0.
- EM 3/100, contains_gold 52/100 (đã sửa từ 53/100: câu 33 đáp án
  `<|NotEnoughtInfo|>`, đáp án vàng "no" là chuỗi con của token nên hàm đo
  đếm thừa 1 câu; giá trị W&B đã log 0,53 mang cùng lỗi), LLM Judge
  (Qwen2.5 7B) 61/100 (acc 0,61).
- Độ trễ: trung bình 34,9 giây/câu, max 138,9 giây
  (`latency_s_mean 34.9`, `latency_s_max 138.9`); tổng suy ra khoảng 3.490 giây.
- Đáp án bất thường đếm từ log: `got='None'` ở 12 câu
  (qa_idx 11, 17, 24, 42, 48, 51, 67, 71, 72, 86, 98, 100);
  `got='<|NotEnoughtInfo|>'` ở 12 câu (đính chính 19/12/2026: đếm lại từ dữ liệu từng câu, thay số 10 đếm từ log)
  (qa_idx 6, 15, 33, 36, 58, 63, 68, 74, 88, 102). Không có traceback làm hỏng
  lượt; một lỗi không fatal đã ghi ở các lần kiểm tra trước:
  `AttributeError: 'Neo4jGraphConnector' object has no attribute 'execute_query'`
  ở nhánh kiểm tra/đếm nút, lượt chạy vẫn qua Memorize và đủ 100 câu QA.

### RAM/VRAM

- Ảnh chụp trong log (không phải đỉnh đo riêng): RAM tổng 31 GiB, used lần lượt
  4,5 / 13 / 17 / 12 GiB ở các thời điểm ghi log.
- VRAM: Tesla T4 15360 MiB x2; mức dùng ghi được GPU 0: 5021 MiB rồi 7349 MiB,
  GPU 1: 3 MiB - chỉ GPU 0 làm việc trong các ảnh chụp này.

## Đối chiếu và giới hạn

- Bài báo HotpotQA BS+NR plan bật: LLM-as-a-Judge 0,75 trên 100 câu (Bảng VI).
  P2 judge cục bộ Qwen2.5 7B: 0,61. Lệch cấu hình: pool 200 tài liệu vàng,
  không tài liệu gây nhiễu, so với đồ thị HotpotQA 3.933 tài liệu của bài báo;
  stack 6 service dựng tay trên Kaggle, Neo4j Community; judge cục bộ thay
  judge của bài báo. EM 3/100 và contains_gold 52/100 là thang tự định nghĩa,
  không so trực tiếp với thang judge của bài báo.
- Độ trễ bài báo HotpotQA 115 giây/câu; P2 đo 34,9 giây/câu ở cấu hình thu nhỏ
  trên.
- 24/100 câu trả `None` hoặc `<|NotEnoughtInfo|>` là nhóm lỗi lớn nhất cần phân
  tích trước khi kết luận chất lượng truy hồi/suy luận.

## Việc còn lại

1. Đăng nhập W&B/CoreWeave để kiểm chứng run `36zg8fis` trực tiếp và hoàn thiện
   report theo thứ tự dựng đồ thị, độ trễ, chất lượng, hệ thống; biểu đồ chỉ từ
   log thật trên W&B.
2. Phân tích lỗi 24 câu `None`/`<|NotEnoughtInfo|>` và nhánh `execute_query`.
3. P3 chưa khởi động: chờ Triệu chốt (cùng pool 200 tài liệu, đồ thị dựng lại mỗi lượt, tắt plan enhancement, rồi
   BS+WC theo kế hoạch P2).
