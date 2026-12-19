# PersonalAI 2.0 - Kế hoạch P2 (18/12/2026)

## Trạng thái P1

- Version 9: Memorize 20/20, 8,62 phút, 2,319 tài liệu/phút. QA 20 câu, EM 2/20, contains_gold 8/20, độ trễ trung bình 16,1 giây/câu. W&B run `6wtx9pzh`.
- Cấu hình P1: weak reasoner + naive BFS. Không có plan, clue-query, tổng hợp 2 tầng của medium reasoner. Chất lượng thấp là hệ quả cấu hình dự kiến, không phải lỗi còn sửa được trong phạm vi P1.
- Sửa thêm ở P1 chỉ còn giá trị chẩn đoán: phân nhóm 18 câu EM sai, kiểm tra nhánh `execute_query` ở cell đếm nút. Không đổi kết luận P1, không chặn P2. Thực hiện song song khi phân tích lỗi sau P2/P3.

## Cấu hình P2

| Hạng mục | Giá trị |
| --- | --- |
| Notebook | `01-personalai-2.0/kaggle-personalai-p2.ipynb` |
| Dữ liệu | 100 câu đầu `qa_pairs.csv`, pool 200 tài liệu vàng từ `relevant_contexts.csv` |
| Đồ thị | `hotpotqa_p2_100q`, Memorize 200 tài liệu |
| Mô hình | Qwen2.5 7B qua Ollama, embedding multilingual-e5-large |
| Reasoner | medium, tối đa 8 bước kế hoạch |
| Plan enhancement | bật (`plan_enhancment=True`) |
| Truy hồi | BS+NR: mixture BeamSearch + NaiveRetriever |
| Siêu tham số | max_depth 3, max_paths 18, Naive max_k 50, filter max_k 50, clue-query tối đa 8 |
| Tiền xử lý | tắt cả ba: denoising, enhancing, decomposition |
| Tracking | W&B run `P2-BS-NR-plan-on`, metric tích lũy `qa/em_cum`, `qa/latency_mean_cum` qua `log_qa`, step đơn điệu |
| Checkpoint | `qa_results.jsonl` ghi và fsync từng câu, resume bỏ qua câu đã có; Memorize resume theo file item |
| Sửa lỗi giữ nguyên | langchain-community 0.3.31 + langchain-core 0.3.78, faiss-cpu 1.12.0, UserSecretsClient lấy WANDB_API_KEY, makedirs results, neo4j==6.4.1 + import check, import truy hồi đúng commit 82bf3ac |

## Lệch so với bài báo

- Pool 200 tài liệu vàng cho 100 câu, không có tài liệu gây nhiễu. Bài báo dựng đồ thị HotpotQA 3.933 tài liệu, 35 giờ. Điểm P2 dễ hơn bài báo, ghi nhãn tái hiện thu nhỏ.
- Chấm EM và contains_gold tự định nghĩa. Bài báo chấm LLM-as-a-Judge, HotpotQA BS+NR plan bật 0,75 trên 100 câu (Bảng VI). Hai thang điểm không so trực tiếp.
- Stack 6 service dựng tay trên Kaggle, Neo4j Community thay Enterprise, commit 82bf3ac thay HEAD v2.4.2.
- Độ trễ bài báo HotpotQA 115 giây/câu, 44 lượt gọi LLM/câu (Bảng XXIII, XXVIII). P2 đo riêng, ghi kèm cấu hình.

## Ước tính thời gian từ số đo P1

- Setup, cài đặt, tải mô hình: khoảng 10 phút.
- Memorize 200 tài liệu ở 2,319 tài liệu/phút: khoảng 86 phút.
- QA medium: chưa có số đo. Mốc dưới từ P1 weak 16,1 giây/câu cho 27 phút/100 câu; mốc bài báo 115 giây/câu cho 192 phút/100 câu. Kế hoạch theo khoảng 1,5-3,5 giờ cho QA.
- Tổng một lượt: khoảng 2,5-5 giờ. Vượt một phiên Kaggle thì dừng ở checkpoint, chạy tiếp phiên sau, không mất câu đã xong.

## Quy trình chạy

1. Notebook Kaggle mới từ `kaggle-personalai-p2.ipynb`, Private, GPU T4 x2, Internet bật, gắn secret `WANDB_API_KEY`.
2. Save & Run All. Kiểm tra cell tracking in link W&B, cell pip in `neo4j driver OK, version: 6.4.1`.
3. Kiểm tra mỗi 30 phút: docs_done, docs_per_min, qa/em_cum, qa/latency_mean_cum, RAM/VRAM. Lỗi thì sửa ngay, cùng một lỗi tối đa 3 lần.
4. Xong: đọc summary, đối chiếu Bảng VI, đẩy kết quả có ý nghĩa lên GitHub, hoàn thiện report W&B theo thứ tự dựng đồ thị, độ trễ, chất lượng, hệ thống.

## Điều kiện dừng

- Hết quota GPU Kaggle hoặc phiên bị cắt: giữ checkpoint, chạy tiếp phiên sau.
- Cùng một lỗi sửa 3 lần không qua: dừng, ghi lỗi và log, báo Triệu.
- Memorize dưới 1 tài liệu/phút sau 30 phút đầu: dừng kiểm tra service và Ollama trước khi tốn thêm quota.
- QA lỗi trên 20% số câu đã chạy: dừng, phân tích lỗi, không chạy hết 100 câu.

## Tiêu chí qua cổng P2

- Memorize 200/200, đồ thị đếm được nút và quan hệ qua Neo4j.
- QA đủ 100 câu, n_error ghi rõ, EM và contains_gold trên 100 câu.
- Bảng đối chiếu Bảng VI kèm lệch cấu hình và lệch thang chấm.
- Biểu đồ W&B sinh từ log thật: Memorize, độ trễ từng câu, EM tích lũy, RAM/VRAM.
- Đạt các mục trên thì sang P3: cùng pool 200 tài liệu, đồ thị dựng lại mỗi lượt, tắt plan enhancement, rồi BS+WC.

## Điểm cần Triệu chốt trước khi chạy

1. Pool 200 tài liệu vàng như kế hoạch, hay thêm tài liệu gây nhiễu từ pool 3.933 để khó hơn và gần bài báo hơn, đổi lại Memorize dài hơn.
2. Trần giờ GPU cho P2 và chấp nhận chia 2 phiên Kaggle nếu QA medium chậm.
3. Chấm bổ sung LLM-as-a-Judge cục bộ sau EM hay chỉ EM và contains_gold.
