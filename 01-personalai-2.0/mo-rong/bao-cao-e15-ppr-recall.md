# E1.5 - PPR reranker: thí điểm recall supporting facts

Plan hoàn thiện hai bài 31/12/2026, bước E1.5 (mặc định PPR kiểu HippoRAG 2).
Chạy 02/01/2027 trên Kaggle CPU, notebook `personalai-e15-ppr-recall-pilot`
Version 1 (scriptVersionId 391601069), Complete 36,8 giây, private, Internet bật,
secret WANDB_API_KEY gắn qua Kaggle Secrets. W&B run `E1.5-ppr-recall-pilot`
id `7k55wcrs`, project `personalai-2.0`. Quota GPU Kaggle còn 9 giờ 57 phút/30 giờ
trước lượt chạy; lượt này CPU nên không tốn quota GPU. Số liệu kiểm chứng lại bằng
chạy local cùng code/cùng dữ liệu: khớp toàn bộ metric trong log Kaggle, chỉ latency
khác theo máy. File `du-lieu-e15/summary.json` và `per_question.jsonl` là bản tái tạo
local đó.

## Thiết kế

- Pool 200 context hỗ trợ của 100 câu HotpotQA đầu (`relevant_contexts.csv` lọc theo
  `qa_idxes` giao 100 `qa_idx` đầu). Mỗi câu đúng 2 tài liệu vàng theo title.
  Pool không có tài liệu gây nhiễu ngoài 200 context này.
- Mốc TF-IDF: câu hỏi so title+context, word 1-2 gram, idf log, cosine.
- Mốc truy hồi hiện tại: thứ tự title suy từ `retrieved_documents` (nút hyper) trong
  trace E1.4 điều kiện gốc, map hyper sang episodic qua cạnh đồ thị đóng băng E1.4,
  khử trùng lặp giữ thứ tự đầu. 8/100 câu trace không có tài liệu truy hồi nào.
- PPR: đồ thị đóng băng E1.4 gốc 5.376 đỉnh/13.331 cạnh, cạnh vô hướng, hạt giống là
  đỉnh object có tên xuất hiện nguyên văn (lowercase, substring) trong câu hỏi, bỏ hạt
  giống là chuỗi con của hạt giống dài hơn. Trung bình 4,9 hạt giống/câu, min 1, max 11,
  không câu nào phải fallback TF-IDF. Xếp hạng đỉnh episodic theo điểm PPR.
  1/200 tài liệu (Masakazu Katsura) không có đỉnh episodic trong đồ thị E1.4
  (199 episodic) nên PPR không xếp hạng được tài liệu đó.
- Cấu hình chính khai báo trước: PPR alpha=0,5. Quét phụ alpha 0,15/0,3 và hybrid
  PPR (alpha 0,5) + TF-IDF chuẩn hóa min-max theo câu hỏi, trọng số PPR 0,25/0,5/0,75.
- Metric: recall@2, recall@5 (tỉ lệ tài liệu vàng trong top-k), both@2, both@5
  (cả 2 tài liệu vàng trong top-k), MRR tài liệu vàng đầu tiên.

## Kết quả

| Cấu hình | recall@2 | recall@5 | both@2 | both@5 | MRR |
|---|---|---|---|---|---|
| TF-IDF | 0,920 | 0,955 | 0,84 | 0,91 | 0,995 |
| Truy hồi hiện tại (trace E1.4) | 0,605 | 0,720 | 0,39 | 0,56 | 0,810 |
| PPR alpha=0,15 | 0,710 | 0,910 | 0,49 | 0,84 | 0,872 |
| PPR alpha=0,3 | 0,690 | 0,895 | 0,45 | 0,81 | 0,876 |
| PPR alpha=0,5 (chính) | 0,615 | 0,880 | 0,36 | 0,79 | 0,838 |
| Hybrid w=0,25 | 0,915 | 0,950 | 0,83 | 0,90 | 0,995 |
| Hybrid w=0,5 | 0,905 | 0,950 | 0,81 | 0,90 | 0,995 |
| Hybrid w=0,75 | 0,910 | 0,955 | 0,82 | 0,91 | 0,995 |

Latency truy hồi trên Kaggle: PPR alpha=0,5 là 6,36 ms/câu. TF-IDF và hybrid không
ghi latency riêng trong summary Kaggle (hybrid latency ghi 0,0 do không đo riêng).

## Cổng và kết luận

Cổng theo plan: cấu hình chính cải thiện recall/both@2/both@5 so cả TF-IDF và truy hồi
hiện tại mới chạy QA 100 câu. Kết quả: **không đạt** (`gate_pass: false`). PPR alpha=0,5
thua TF-IDF ở mọi metric và thua truy hồi hiện tại ở recall@2/both@2, chỉ hơn truy hồi
hiện tại ở recall@5/both@5/MRR. Alpha nhỏ hơn (0,15) tốt hơn alpha=0,5 nhưng vẫn thua
TF-IDF. Hybrid không vượt TF-IDF ở metric nào. Theo plan: dừng ở thí điểm, ghi kết quả
âm, không chạy QA 100 câu với PPR, không mở E1.6 từ E1.5.

Giới hạn đọc số: pool chỉ gồm 200 context hỗ trợ, không có distractor, nên TF-IDF rất
mạnh (both@5 0,91) và trần cải thiện thấp. Hạt giống PPR là khớp tên nguyên văn, không
có liên kết thực thể bằng embedding như HippoRAG 2 đầy đủ. Truy hồi hiện tại đo trên
thứ tự tài liệu suy từ trace, không phải thứ hạng tài liệu gốc của pipeline.

## Trạng thái Bài 1 sau E1.5

E1.2 rerun cổng trace đạt, E1.3 precision 0,9216, E1.4 chênh -3 điểm CI95 [-9;3] không
ngoài nhiễu, E1.5 cổng recall không đạt. E1.6 không mở vì không bước nào có tín hiệu
ngoài nhiễu. Bài 1 trong plan đợt này xong; bước kế tiếp là Bài 2 B2.1 raw từng câu.
