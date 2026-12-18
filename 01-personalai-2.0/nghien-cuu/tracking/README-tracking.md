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

Chưa có lần chạy thật P1 hoàn chỉnh nên chưa có biểu đồ tracking thật nào.
Code trên chỉ phát huy khi Triệu chạy notebook trên Kaggle/Colab có GPU và đặt
khóa W&B. Số chẩn đoán TF-IDF trong `../ket-qua-chay-thu-nhe.json` là log số thật
của lần chạy nhẹ trong VM, không kèm biểu đồ vẽ lại.
