# Tracking và biểu đồ cho lần chạy thật PersonalAI 2.0

Quy tắc của nhóm: biểu đồ phải sinh thật trong quá trình chạy qua web theo dõi thí
nghiệm, log metric theo từng bước. Không vẽ lại biểu đồ từ số liệu sau khi chạy,
không tạo tracking giả. Chưa chạy thật thì chưa có biểu đồ thật.

## Đã chuẩn bị sẵn

- `run_tracker.py`: module gắn tracking, tự chọn backend theo môi trường:
  Weights & Biases khi có `WANDB_API_KEY`, MLflow khi có `MLFLOW_TRACKING_URI`,
  TensorBoard khi có torch, và luôn ghi `tracking-log.jsonl` cục bộ để đối chiếu.
- `kaggle-personalai-p1-tracking.ipynb`: bản sao notebook P1 đã gắn tracking
  (notebook gốc giữ nguyên). Log trong lúc chạy:
  - Memorize: `memorize/docs_done`, `memorize/docs_per_min` mỗi 30 giây theo số
    file item đã xử lý thật, kèm RAM/VRAM.
  - QA: `qa/latency_s`, `qa/em`, `qa/contains_gold` từng câu, kèm RAM/VRAM.
  - Tổng kết: `summary/*` ở cuối run.
- P2/P3 dùng cùng module: đổi `run_name` thành `P2-BS-NR-plan-on`,
  `P3-BS-NR-plan-off`, `P3-BS-WC-plan-on` để web theo dõi tự dựng biểu đồ cột
  so sánh 3 cấu hình và đường latency theo câu từ metric đã log. Khoảng tin cậy
  tính từ điểm từng câu trong `qa_results.jsonl` của lần chạy thật, ghi cỡ mẫu
  kèm biểu đồ khi trích vào báo cáo.

## Mở web theo dõi

1. Weights & Biases (khuyến nghị): tạo tài khoản miễn phí, lấy API key, đặt vào
   Kaggle Secrets (Add-ons, Secrets, tên `WANDB_API_KEY`) hoặc Colab Secrets.
   Không ghi khóa vào notebook. Chạy notebook, link run in ra ở cell khởi tạo
   tracking, mở link đó xem đường cong Memorize/QA theo bước.
2. MLflow: đặt `MLFLOW_TRACKING_URI` trỏ tới server MLflow tự dựng, hoặc chạy
   `mlflow ui` trên máy cá nhân rồi trỏ về thư mục `mlruns` tải về.
3. TensorBoard: tải thư mục `runs/` từ Output của Kaggle về, chạy
   `tensorboard --logdir runs` trên máy cá nhân.

## Phân biệt nguồn biểu đồ trong báo cáo

- Biểu đồ từ tracking của lần chạy thật: ghi tên run, ngày chạy, cấu hình, cỡ mẫu.
- Biểu đồ trích từ bài báo: ghi số bảng/hình của bài báo, không trộn số của mình.
- Sơ đồ minh họa tự vẽ: ghi nhãn "sơ đồ minh họa", không trình bày như kết quả đo.

## Trạng thái hiện tại

Lượt P1 Version 6 trên Kaggle bắt đầu chạy 18/12/2026, run W&B:
https://wandb.ai/24022750-vietnamnet/personalai-2.0/runs/wtmwuk2p
Biểu đồ sinh thật trên W&B trong lúc chạy. Số chẩn đoán TF-IDF trong
`../ket-qua-chay-thu-nhe.json` là log số thật của lần chạy nhẹ trong VM,
không kèm biểu đồ vẽ lại.

## Bố cục panel W&B theo form bài báo gốc

Sắp xếp workspace/report trên W&B thành các mục như cấu trúc kết quả của
bài báo, mỗi panel ghi tên run, cấu hình, cỡ mẫu:

1. Dựng đồ thị (Memorize): đường `memorize/docs_done` và
   `memorize/docs_per_min` theo thời gian.
2. Độ trễ hỏi đáp: đường `qa/latency_s` từng câu và `qa/latency_mean_cum`,
   mốc tham chiếu 115 giây/câu của bài báo ghi rõ nguồn.
3. Chất lượng hỏi đáp: đường `qa/em_cum` theo số câu đã trả lời.
4. Ablation 3 cấu hình (P2/P3): biểu đồ cột từ `summary/qa_em_rate` của
   3 run BS+NR plan bật, BS+NR plan tắt, BS+WC plan bật, kèm khoảng tin
   cậy tính từ điểm từng câu và cỡ mẫu.
5. Đánh đổi chất lượng - chi phí: điểm `summary/qa_em_rate` theo
   `summary/qa_latency_mean_s` hoặc số lượt gọi LLM trung bình, mỗi điểm
   một cấu hình.
6. Hệ thống: RAM/VRAM theo bước.

Metric tích lũy `qa/em_cum`, `qa/latency_mean_cum`, `qa/n_done` và
`qa/llm_calls` log qua `RunTracker.log_qa` từ các lượt P2/P3.
