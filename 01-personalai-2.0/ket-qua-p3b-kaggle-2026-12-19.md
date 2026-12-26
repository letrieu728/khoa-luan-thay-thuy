# PersonalAI 2.0 - Kết quả P3b trên Kaggle (19/12/2026)

## Lượt chạy

- Notebook: https://www.kaggle.com/code/letrieuzzzz/personalai-p3b - Version 1,
  Private, GPU T4 x2, Internet bật, secret `WANDB_API_KEY` gắn.
- Bắt đầu 09:21:10 19/12/2026 (+07), chạy 8501,2 giây (2 giờ 21 phút 41 giây),
  trạng thái successful. Output 46 file, gói kết quả `pai-p2-results.tgz`
  2,44 MB (tên gói giữ nguyên tiền tố p2 của notebook).
- Weights & Biases run: `ic0239ke` (`P3-BS-WC-plan-on`), Finished, runtime
  2 giờ 21 phút 15 giây. Số dưới đây đọc từ log Kaggle, `summary.json`,
  `qa_results.jsonl`, `judge_results.jsonl` trong gói output và summary W&B.
- Cấu hình: 100 câu HotpotQA (cùng tập qa_idx với P2/P3a), pool 200 tài liệu
  vàng, medium reasoner, plan enhancement bật (`plan_enhancement=true`), truy
  hồi BS+WC, tiền xử lý tắt, Qwen2.5 7B (`qwen2.5:7b`), embedding
  `multilingual-e5-large`, mã nguồn commit `82bf3ac`, checkpoint từng câu,
  chấm EM + contains_gold + LLM Judge cục bộ Qwen2.5 7B. Chi phí 0 đồng,
  không Modal.
- Biến duy nhất so với P2 (`36zg8fis`, `P2-BS-NR-plan-on`): retriever thứ hai
  NR -> WC (WaterCircles).

## Số đo thật

### Dựng đồ thị (Memorize)

- 200/200 tài liệu, 70,42 phút, 2,840 tài liệu/phút, exit_code 0
  (`results_memorize.json`).
- W&B: `memorize/docs_done` điểm log cuối 199 (trước tài liệu cuối cùng, lệch
  nhỏ so với 200/200 của summary), `memorize/docs_per_min` 2,839,
  `summary/memorize_docs_per_min` 2,84.

### Hỏi đáp (QA) và judge

- 100/100 câu, `n_ok` 100, `n_error` 0, `qa/error` 0.
- EM 2/100 (0,02), contains_gold 49/100 (0,49), LLM Judge cục bộ Qwen2.5 7B
  59/100 (acc 0,59, n=100). Đếm lại từ `qa_results.jsonl` bằng đúng hàm
  `norm` của notebook khớp cả ba số.
- Độ trễ: trung bình 36,0 giây/câu (`qa/latency_mean_cum` 35,972), trung vị
  33,7 giây, tối đa 117,3 giây.
- Đáp án bất thường đếm từ `qa_results.jsonl`: `None` ở 11 câu
  (qa_idx 11, 17, 24, 27, 42, 48, 51, 71, 72, 86, 98);
  `<|NotEnoughtInfo|>` ở 16 câu
  (qa_idx 15, 20, 36, 52, 55, 57, 58, 60, 63, 67, 68, 74, 75, 79, 88, 102).
  Tổng 27/100.
- Cảnh báo judge: 4/11 câu `None` (qa_idx 17, 27, 48, 72) bị judge cục bộ chấm
  CORRECT dù đáp án rỗng. Judge hiệu chỉnh (None/NotEnoughtInfo tính sai):
  55/100 thay vì 59/100. Xem file so sánh 3 cấu hình.
- Lỗi không fatal đã biết: `AttributeError` `execute_query` ở nhánh kiểm tra
  sau Memorize và OpenSearch Permission denied lúc khởi động; QA và judge vẫn
  đủ 100/100.

### RAM/VRAM

- W&B summary: `system/ram_used_gb` 14,65 / `system/ram_total_gb` 31,35,
  `system/vram_used_gb` 7,18 (Tesla T4 x2). Chuỗi thời gian hệ thống ở ảnh
  `hinh-anh/P3b_system_memory_utilization_percent.png` và
  `hinh-anh/P3b_system_gpu_memory_allocated_bytes.png`.

## Biểu đồ

Ảnh panel W&B của run `ic0239ke` trong `hinh-anh/`, tiền tố `P3b_`:
`memorize_docs_done`, `memorize_docs_per_min`, `qa_em_cum`, `qa_contains_gold`
(0/1 từng câu; giá trị cuối ở `summary/qa_contains_gold_rate` 0,49),
`qa_judge_acc`, `qa_latency_s` (từng câu), `qa_latency_mean_cum`,
`system_memory_utilization_percent`, `system_gpu_memory_allocated_bytes`.
Ảnh xuất trực tiếp từ panel thật, chỉ thu nhỏ bề ngang còn 1600 px khi lưu.
Report so sánh riêng tư P2/P3a/P3b trên W&B:
https://forge.coreweave.com/wandb/24022750-vietnamnet/personalai-2.0/reports/Untitled-Report--VmlldzoxODQ1OTI1Nw/edit?draftId=VmlldzoxODQ1OTI1Nw==
(bản nháp riêng tư, chưa publish).

## Đối chiếu nhanh

Bảng đầy đủ 3 cấu hình, khoảng tin cậy, paired win/loss và phân loại lỗi ở
`so-sanh-p2-p3a-p3b-2026-12-19.md`. Tóm tắt: BS+WC so với BS+NR (cùng plan
bật) judge thô 59 so với 61, judge hiệu chỉnh 55 so với 52, contains_gold 49
so với 52, EM 2 so với 3, độ trễ trung bình 36,0 so với 34,9 giây/câu.
Chênh lệch đều nằm trong khoảng tin cậy 95% của n=100, không kết luận hơn
kém chắc chắn. Báo cáo gửi thầy chờ Triệu duyệt, không tự gửi.
