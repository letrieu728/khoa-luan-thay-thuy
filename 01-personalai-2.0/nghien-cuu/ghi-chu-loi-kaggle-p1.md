# Ghi chú lỗi Kaggle P1 và cách sửa (18/12/2026)

## Trạng thái thật đã kiểm tra trên Kaggle

- Notebook `personalai-p1` private, GPU T4 x2, RAM máy 31 Gi, sau Cell 3 dùng
  3,7 Gi, VRAM mỗi T4 15.360 MiB.
- Version 2 (30/11/2026 01:33 +07) FAILED sau 8 phút 56 giây. Version 1 cũng
  Failed sau 8 phút 34 giây.
- Cell 1-6 chạy, Cell 7 lỗi `ModuleNotFoundError: No module named
  'langchain_community'`.
- Cell 9 Memorize, Cell 11 QA, Cell 12 summary, Cell 13 đóng gói chưa từng chạy.
  Output 0 file. Chưa có số Memorize, latency hay EM nào. Không suy diễn lượt
  chạy "sắp xong": nó hỏng ở khâu import, trước khi nạp tài liệu đầu tiên.

## Nguyên nhân

Notebook cài `langchain-core` nhưng thiếu `langchain-community`. Code gốc import
eager mọi vendor connector, trong đó
`src/db_drivers/vector_driver/connectors/dense/InMemoryVectorConnector.py` import
`FAISS`, `InMemoryDocstore`, `DistanceStrategy` từ `langchain_community`, nên
`from src import ...` chết ngay dù P1 không dùng connector in-memory đó.

## Cách sửa đã áp vào notebook

- Thêm `langchain-community==0.3.31`, đúng ghim trong
  `deployment/requirements.txt` của repo gốc.
- Ghim `langchain-core==0.3.78`: metadata của langchain-community 0.3.31 yêu cầu
  `langchain-core>=0.3.78,<2.0` và `langchain>=0.3.27,<2.0` (kiểm tra trực tiếp
  từ wheel trên PyPI ngày 18/12/2026). Ghim core ở dòng 0.3 thay vì để pip lấy
  bản 1.x mới nhất, tránh vỡ import chain của community 0.3.31.
- Ghim `faiss-cpu==1.12.0` theo requirements của repo, vì FAISS của
  langchain_community cần faiss thật ở tầng dưới.
- Thêm `wandb` vào danh sách cài để tracking web chạy được khi có khóa.
- Đổi marker pip thành `.pip_done_v3` để phiên resume không bỏ qua bước cài mới.
- Cell 7 thêm kiểm tra import `langchain_community` và
  `langchain_community.vectorstores` vào bảng NEED, lỗi sẽ lộ ngay ở cell chẩn
  đoán thay vì chết giữa chừng ở import src.
- Mọi cell code đã kiểm tra cú pháp. Chưa chạy lại trên Kaggle, nên đây là bản
  sửa đã kiểm chứng tĩnh, chưa phải bằng chứng pipeline chạy hết.

## Bản notebook dùng cho lượt chạy tiếp theo

- `../kaggle-personalai-p1-tracking.ipynb`: bản đã sửa kèm tracking log metric
  theo bước cho web theo dõi (Memorize docs/phút, latency và EM từng câu,
  RAM/VRAM). Đặt `WANDB_API_KEY` trong Kaggle Secrets trước khi Save & Run All
  để biểu đồ sinh thật trên Weights & Biases trong lúc chạy.
- `../kaggle-personalai-p1.ipynb`: bản đã sửa không tracking, giữ làm đối chứng.

## Rủi ro còn lại sau sửa này

Import chain còn nhiều gói eager khác; qua được langchain_community có thể lộ
thiếu gói tiếp theo ở Cell 7 hoặc lỗi khởi tạo MemPipeline ở Cell 9 như các lần
chạy Colab 26-27/11 đã gặp. Mỗi lỗi mới ghi vào file này kèm cách sửa, không
đẩy log rác lên GitHub.
