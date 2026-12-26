# PersonalAI 2.0 - Kết quả P3a trên Kaggle (19/12/2026)

## Lượt chạy

- Notebook: https://www.kaggle.com/code/letrieuzzzz/personalai-p3a - Version 1,
  Private, GPU T4 x2, Internet bật, secret `WANDB_API_KEY` gắn.
- Bắt đầu 23:52:50 18/12/2026 (+07), chạy 10179,4 giây (2 giờ 49 phút 39 giây),
  trạng thái successful. Output 170,94 MB, 46 file.
- Weights & Biases run: `iw4fu26t` (`P3-BS-NR-plan-off`), Finished, runtime
  2 giờ 49 phút 12 giây. Số dưới đây đọc từ log Kaggle, `summary.json`,
  `qa_results.jsonl`, `judge_results.jsonl` trong gói output
  `pai-p2-results.tgz` (tên thư mục/gói giữ nguyên tiền tố p2 của notebook)
  và summary W&B.
- Cấu hình: 100 câu đầu HotpotQA, pool 200 tài liệu vàng, medium reasoner,
  plan enhancement tắt (`plan_enhancement=false`), truy hồi BS+NR, tiền xử lý
  tắt, Qwen2.5 7B (`qwen2.5:7b`), embedding `multilingual-e5-large`, mã nguồn
  commit `82bf3ac`, checkpoint từng câu, chấm EM + contains_gold + LLM Judge
  cục bộ Qwen2.5 7B. Chi phí 0 đồng, không Modal.
- Biến duy nhất so với P2 (`36zg8fis`, `P2-BS-NR-plan-on`): plan enhancement
  bật -> tắt.

## Số đo thật

### Dựng đồ thị (Memorize)

- 200/200 tài liệu, 86,89 phút, 2,302 tài liệu/phút, exit_code 0
  (`results_memorize.json`: `"docs": 200, "minutes": 86.89,
  "docs_per_min": 2.302`).
- Đồ thị: docs=200, entities=1363, events=1211, relations=1950, mentions=200,
  chunks=200.
- W&B: `memorize/docs_done` điểm log cuối 199 (trước tài liệu cuối cùng, lệch
  nhỏ so với 200/200 của summary), `memorize/docs_per_min` 2,298,
  `summary/memorize_docs_per_min` 2,302.

### Hỏi đáp (QA) và judge

- 100/100 câu, `n_ok` 100, `n_error` 0, `qa/error` 0.
- EM 3/100 (0,03), contains_gold 47/100 (0,47, đã sửa từ 48/100: câu 59
  đáp án `None`, đáp án vàng "no" là chuỗi con của "None" nên hàm đo đếm
  thừa 1 câu; giá trị W&B đã log 0,48 mang cùng lỗi), LLM Judge cục bộ Qwen2.5 7B
  57/100 (acc 0,57, n=100).
- Độ trễ: trung bình 42,5 giây/câu (`qa/latency_mean_cum` 42,511), tối đa
  132,9 giây (`max_seconds_per_question` trong `summary.json`).
- Đáp án bất thường đếm từ `qa_results.jsonl`: `None` ở 9 câu
  (qa_idx 17, 24, 27, 48, 51, 59, 72, 86, 98);
  `<|NotEnoughtInfo|>` ở 16 câu
  (qa_idx 1, 11, 15, 21, 23, 41, 58, 61, 67, 68, 71, 74, 80, 85, 88, 90).
  Tổng 25/100, dưới ngưỡng dừng 40/100 trong `ke-hoach-p3.md`.
- Traceback duy nhất: lỗi không fatal đã biết
  `AttributeError: 'Neo4jGraphConnector' object has no attribute
  'execute_query'` ở nhánh kiểm tra/đếm nút sau Memorize, QA và judge vẫn chạy
  đủ 100/100.

### RAM/VRAM

- W&B summary: `system/ram_used_gb` 15,04 / `system/ram_total_gb` 31,35,
  `system/vram_used_gb` 7,18 (Tesla T4 x2). Chuỗi thời gian hệ thống ở ảnh
  `hinh-anh/P3a_system_memory_utilization_percent.png` và
  `hinh-anh/P3a_system_gpu_memory_allocated_bytes.png`.

## Biểu đồ

Ảnh panel W&B của run `iw4fu26t` trong `hinh-anh/`, tiền tố `P3a_`:
`memorize_docs_done`, `memorize_docs_per_min`, `qa_em_cum`,
`qa_contains_gold` (0/1 từng câu; W&B không có panel contains_gold tích lũy,
giá trị cuối ở `summary/qa_contains_gold_rate` 0,48), `qa_judge_acc`,
`qa_latency_s` (từng câu), `qa_latency_mean_cum`,
`system_memory_utilization_percent`, `system_gpu_memory_allocated_bytes`.
Ảnh xuất trực tiếp từ panel thật, chỉ thu nhỏ bề ngang còn 1600 px khi lưu.

## Đối chiếu P2 (plan enhancement bật -> tắt)

| Chỉ số | P2 plan bật | P3a plan tắt |
| --- | --- | --- |
| Memorize | 200/200, 68,79 phút, 2,907 tài liệu/phút | 200/200, 86,89 phút, 2,302 tài liệu/phút |
| EM | 3/100 | 3/100 |
| contains_gold | 52/100 | 47/100 |
| Judge cục bộ | 61/100 | 57/100 |
| Độ trễ trung bình | 34,9 giây/câu | 42,5 giây/câu |
| Độ trễ tối đa | 138,9 giây | 132,9 giây |
| `None` | 12 | 9 |
| `<|NotEnoughtInfo|>` | 12 | 16 |
| Tổng hai nhóm | 24/100 | 25/100 |

- Tắt plan enhancement: judge giảm 4 điểm, contains_gold giảm 5 điểm, EM giữ
  nguyên 3/100, độ trễ trung bình tăng 7,6 giây/câu. Nhóm `None` giảm 3 câu,
  nhóm `<|NotEnoughtInfo|>` tăng 4 câu.
- Giới hạn giữ nguyên như P2: pool 200 tài liệu vàng không tài liệu gây nhiễu
  so với đồ thị HotpotQA 3.933 tài liệu của bài báo, stack dựng tay trên
  Kaggle, judge cục bộ Qwen2.5 7B tự chấm thay judge của bài báo. EM và
  contains_gold là thang tự định nghĩa.
- Memorize chậm hơn P2 (2,302 so với 2,907 tài liệu/phút) ở cùng 200 tài liệu;
  bước dựng đồ thị không thuộc biến ablation, ghi kèm khi so độ trễ và thời
  gian chạy.

## Việc tiếp theo

1. Chạy P3b (`P3-BS-WC-plan-on`, BS+WC, plan enhancement bật) từ
   `kaggle-personalai-p3b-bs-wc.ipynb`, Private, GPU T4 x2, Internet bật,
   secret `WANDB_API_KEY` gắn.
2. Đủ P2/P3a/P3b: bảng 3 cấu hình, biểu đồ so sánh trên W&B từ dữ liệu từng
   câu thật (ablation kèm khoảng tin cậy, heatmap câu hỏi x cấu hình, scatter
   độ trễ x chất lượng, paired win/loss, phân loại lỗi
   `None`/`<|NotEnoughtInfo|>`/sai nội dung), trích ảnh vào `hinh-anh/`.
3. Phân nhóm lỗi và trace đúng/sai theo `ke-hoach-p3.md`. Báo cáo gửi thầy
   chờ Triệu duyệt, không tự gửi.
