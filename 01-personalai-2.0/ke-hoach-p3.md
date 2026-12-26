# PersonalAI 2.0 - Kế hoạch P3 (18/12/2026)

## Trạng thái P2

- Version 2, chạy 8.249,9 giây. Memorize 200/200, 68,79 phút, 2,907 tài liệu/phút.
- QA 100/100, n_error 0. EM 3/100, contains_gold 52/100 (sửa từ 53/100, câu 33 đáp án
  `<|NotEnoughtInfo|>` bị hàm đo đếm thừa), LLM Judge cục bộ Qwen2.5 7B 61/100.
- Độ trễ trung bình 34,9 giây/câu, tối đa 138,9 giây. W&B run `36zg8fis` (`P2-BS-NR-plan-on`).
- Cấu hình: pool 200 tài liệu vàng, medium reasoner, plan enhancement bật, BS+NR, max_paths 18, filter max_k 50, clue-query tối đa 8, tiền xử lý tắt.

## Phân tích lỗi P2

| Nhóm | Số câu | Cơ chế | Thuộc phạm vi |
| --- | --- | --- | --- |
| Trả `None` | 12 | Tổng hợp cuối không sinh đáp án, pipeline trả rỗng quy về chuỗi `None` | Ngoài ablation: sửa prompt/tổng hợp là đổi biến thứ hai, không làm ở P3. Ghi đếm riêng từng cấu hình để so sánh |
| Trả `<|NotEnoughtInfo|>` | 12 | Prompt tổng hợp chặt (strict_answers_summarisation) yêu cầu token này khi bằng chứng truy hồi không đủ; truy hồi hoặc khớp entity thiếu bằng chứng | Một phần thuộc ablation: P3a tắt plan enhancement và P3b đổi BS+WC đo trực tiếp nhóm này tăng hay giảm. Không sửa prompt ở P3 |
| EM thấp, contains_gold/judge cao hơn | EM 3, contains 52, judge 61 | Đáp án dài dạng câu, EM so khớp chuỗi gần như luôn trượt; contains_gold và judge đo nội dung | Thang đo, không phải lỗi pipeline. P3 giữ cả ba thang, kết luận chính theo judge và contains_gold, EM ghi kèm |
| `execute_query` AttributeError | 1 nhánh kiểm tra | Nhánh đếm nút gọi phương thức không tồn tại ở commit 82bf3ac, không fatal | Ngoài ablation. Không sửa ở P3 để giữ nguyên điều kiện so sánh, ghi trong báo cáo |

- 24/100 câu `None`/`NotEnoughtInfo` là nhóm lỗi lớn nhất. Nếu hai cấu hình P3 giữ nguyên tỉ lệ này, kết luận chất lượng phải ghi kèm giới hạn đó, không kết luận riêng về truy hồi.
- Phân nhóm chi tiết 10 câu sai theo nguyên nhân (không tìm thấy bằng chứng, kế hoạch sai, tổng hợp sai) thực hiện sau P3 trên trace của cả ba cấu hình, theo lộ trình README.

## Cấu hình P3

| Hạng mục | P2 (đã chạy) | P3a | P3b |
| --- | --- | --- | --- |
| Notebook | `kaggle-personalai-p2.ipynb` | `kaggle-personalai-p3a-plan-off.ipynb` | `kaggle-personalai-p3b-bs-wc.ipynb` |
| W&B run | `P2-BS-NR-plan-on` | `P3-BS-NR-plan-off` | `P3-BS-WC-plan-on` |
| Plan enhancement | bật | tắt (`plan_enhancment=False`) | bật |
| Truy hồi | BS+NR | BS+NR | BS+WC (`watercircles`, hyper_num 15, episodic_num 15, chain_triplets_num 25, other_triplets_num 6 theo Phụ lục D) |
| Biến thay đổi | mốc | duy nhất plan enhancement | duy nhất retriever thứ hai |
| Giữ nguyên | - | 100 câu đầu, pool 200, medium, tối đa 8 bước, clue-query 8, filter max_k 50, tiền xử lý tắt, Qwen2.5 7B, multilingual-e5-large, checkpoint từng câu, tracking, judge cục bộ | như P3a |

- Import đối chiếu mã nguồn commit 82bf3ac: `WaterCirclesSearchConfig` tại `src/pipelines/qa/knowledge_retriever/traversal_methods/WaterCirclesTripletsRetriever.py`, tên retriever `watercircles` trong bảng đăng ký mixture. Mặc định mã nguồn hyper_num 25, P3b đặt 15 theo Phụ lục D bài báo, ghi rõ lệch mặc định mã nguồn.
- Cell judge 11b đã đưa vào cả hai notebook P3 (P2 thêm tay trên Kaggle): Ollama 127.0.0.1:11437, temperature 0, checkpoint `judge_results.jsonl`, log `qa/judge_acc`. Ghi nhãn tự chấm.
- Cú pháp: 19 cell mỗi notebook, kiểm tra đạt.

## Đồ thị Memorize

- Notebook không nạp checkpoint đồ thị từ phiên Kaggle khác: đồ thị nằm trong Neo4j/Qdrant/OpenSearch/MongoDB của phiên P2, phiên mới không có. Resume chỉ trong cùng phiên theo file item.
- Mỗi lượt P3 dựng lại đồ thị 200 tài liệu: 68,79 phút theo số đo P2. Hai lượt: khoảng 138 phút dựng đồ thị.
- Phương án tái dùng: đóng gói output P2 (159,33 MB, 47 file) làm Kaggle Dataset rồi khôi phục service từ dump. Chưa kiểm chứng quy trình khôi phục, không đưa vào P3 để tránh biến phụ. Chỉ làm nếu Triệu chốt tiết kiệm quota.

## Ước tính thời gian từ số đo P2

| Hạng mục | P3a | P3b |
| --- | --- | --- |
| Setup, cài đặt, tải mô hình | khoảng 10 phút | khoảng 10 phút |
| Memorize 200 tài liệu ở 2,907 tài liệu/phút | khoảng 69 phút | khoảng 69 phút |
| QA 100 câu | P2 đo 34,9 giây/câu, tổng khoảng 58 phút; tắt plan enhancement bỏ bước viết lại kế hoạch, ước tính 45-60 phút | chưa có số đo WaterCircles; ước tính 60-90 phút |
| Judge 100 câu | khoảng 15-30 phút | khoảng 15-30 phút |
| Tổng một lượt | khoảng 2,3-2,8 giờ | khoảng 2,6-3,3 giờ |

- Tổng P3 hai lượt: khoảng 5-6 giờ GPU T4 x2, chia hai phiên Kaggle riêng.

## Quy trình chạy

1. Thứ tự: P3a trước, P3b sau. Mỗi lượt một notebook Kaggle mới từ file tương ứng, Private, GPU T4 x2, Internet bật, gắn secret `WANDB_API_KEY`.
2. Save & Run All. Kiểm tra cell tracking in link W&B đúng tên run, cell pip in `neo4j driver OK, version: 6.4.1`.
3. Kiểm tra mỗi 30 phút: docs_done, docs_per_min, qa/em_cum, qa/latency_mean_cum, qa/judge_acc, RAM/VRAM. Lỗi sửa ngay, cùng một lỗi tối đa 3 lần.
4. Xong mỗi lượt: đọc summary, đếm `None`/`NotEnoughtInfo`, đẩy kết quả có ý nghĩa lên GitHub, trích ảnh biểu đồ W&B có ý nghĩa vào `hinh-anh/`.

## Điều kiện dừng

- Hết quota GPU hoặc phiên bị cắt: giữ checkpoint, chạy tiếp phiên sau.
- Cùng một lỗi sửa 3 lần không qua: dừng, ghi lỗi và log, báo Triệu.
- Memorize dưới 1 tài liệu/phút sau 30 phút đầu: dừng kiểm tra service và Ollama.
- QA lỗi trên 20% số câu đã chạy: dừng, phân tích lỗi, không chạy hết 100 câu.
- Nhóm `None` + `NotEnoughtInfo` vượt 40/100 câu ở P3a: dừng trước P3b, báo Triệu, vì ablation không còn đo được đóng góp cấu hình.

## Tiêu chí qua cổng Bài 1

- Bảng 3 cấu hình đủ 100 câu mỗi cấu hình: EM, contains_gold, judge, độ trễ trung bình, đếm `None`/`NotEnoughtInfo`.
- Kết luận đóng góp plan enhancement trên tập con này, đối chiếu Bảng VI bài báo (BS+NR bật 0,75, tắt 0,58; BS+WC bật 0,73, theo báo cáo nghiên cứu), ghi lệch pool, stack và judge tự chấm.
- Phân nhóm lỗi 10 câu sai, một trace đúng, một trace sai.
- Biểu đồ W&B sinh từ log thật cho cả ba run, ảnh trích chọn lọc trong `hinh-anh/`.
- Báo cáo Bài 1 viết xong, Triệu duyệt trước khi gửi thầy. Đạt các mục trên mới mở Bài 2 TKG-Thinker.

## Điểm cần Triệu chốt trước khi chạy

1. Chạy P3a ngay, hay gộp hai lượt vào một phiên dài nếu quota cho phép.
2. Dựng lại đồ thị mỗi lượt (69 phút/lượt) hay thử khôi phục từ output P2 để tiết kiệm quota, chấp nhận rủi ro quy trình chưa kiểm chứng.
3. Trần giờ GPU cho P3, mốc tham chiếu khoảng 5-6 giờ cho hai lượt.
