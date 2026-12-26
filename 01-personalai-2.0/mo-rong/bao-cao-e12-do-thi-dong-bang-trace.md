# E1.2 Đồ thị đóng băng và trace

Ngày chạy: 26/12/2026. Nơi chạy: Kaggle GPU T4 x2, notebook private
`personalai-e12-frozen-graph-trace` Version 1, tổng 8.450,1 giây
(2 giờ 20 phút 50 giây), 0 đồng, không Modal. W&B project
`personalai-2.0`, run `E1.2-frozen-graph-trace` (id `gqm9qrfa`),
Finished, runtime 2 giờ 20 phút 25 giây.
Cấu hình như P2: pool 200 tài liệu vàng của 100 câu HotpotQA đầu, medium
reasoner, plan enhancement bật, BS+NR, max_paths 18, filter max_k 50,
clue-query tối đa 8, tiền xử lý tắt, commit gốc 82bf3ac, qwen2.5:7b,
multilingual-e5-large, seed 42, temperature 0.

## Memorize và đồ thị đóng băng

- Memorize 200/200 tài liệu, 70,25 phút, 2,847 tài liệu/phút, exit_code 0.
  W&B summary ghi memorize/docs_done 199 do bước log cuối, log Kaggle và
  summary.json ghi 200.
- Đồ thị `hotpotqa_e12_frozen_100q`: 5.376 đỉnh (object 3.460, hyper
  1.717, episodic 199), 13.331 cạnh (simple 1.963, hyper 5.508, episodic
  5.860), mean_degree 4,9594, max_degree 101, isolated_nodes 0,
  dropped_embedding_keys rỗng.
- graph_sha256
  `c00a38180baea69c9382a7e078592c5ebdbb30e565a8d6e05fd93a85669224d1`.
  Kiểm chứng độc lập trên gói Output tải về: nodes.jsonl 5.376 dòng,
  SHA-256 `d7798ca3d38683b2602c64edb8e74f963e6cff357bf9f41d5b4c602d438a3199`;
  edges.jsonl 13.331 dòng, SHA-256
  `7d65da540d05644f6877d3f79aba6fd247fad1b0efe0279683333c350ffddea6`;
  cả hai khớp graph_manifest.json. Bảng đỉnh/cạnh đầy đủ và trace_e12.jsonl
  giữ ở Kaggle Output (`pai-e12-results.tgz`) và bản local, không đẩy lên
  GitHub vì dung lượng; manifest, thống kê, summary, kết quả từng câu và
  mẫu chấm tay ở `du-lieu-e12/`.

## QA 100 câu trên đồ thị đóng băng

- 100/100 câu có kết quả, 0 lỗi. contains_gold 54/100, EM 4/100, latency
  trung bình 35,995 giây/câu (summary làm tròn 36,0), tối đa 141,9 giây.
  Tính lại độc lập từ qa_results.jsonl và trace_e12.jsonl cho cùng
  54/100, 4/100, 35,995 giây sau khi sửa lỗi hàm đo ở mục dưới.
  W&B: qa/contains_gold_cum 0,55 (giá trị đã log, mang cùng lỗi đếm
  thừa 1 câu), qa/em_cum 0,04, qa/latency_mean_cum 35,995, qa/error 0.
- So với P2 (contains_gold 53/100, EM 3/100, latency 34,9 giây): đồ thị
  xây lại mỗi lượt nên đây không phải so sánh một biến; không kết luận
  hơn kém từ chênh 1 câu. Cùng lỗi hàm đo này dính P3a, contains_gold
  P3a sửa từ 48 xuống 47; thứ tự P2 > P3b > P3a không đổi.
- Mẫu chấm tay bất đồng: 70 câu (`du-lieu-e12/hand_audit_sample.jsonl`)
  đã chấm tay, đúng 50/70. contains_gold trong mẫu 51/70: 1 dương tính
  giả ở câu 59, đáp án `None` mà đáp án vàng "no" là chuỗi con của
  "None" nên hàm đo tính nhầm là chứa đáp án; âm tính giả trong mẫu 0.
  Đây là lỗi hàm đo, contains_gold toàn bộ sửa từ 55/100 xuống 54/100.
  Judge phụ thứ tự A, chưa chạy trong E1.2.

## Cổng trace: chưa đạt đầy đủ

summary.json ghi gate_pass true theo tiêu chí trường có mặt, nhưng kiểm
chứng nội dung cho thấy cổng chưa đạt đầy đủ:

- trace_e12.jsonl đủ 100 bản ghi, graph_sha256 khớp cả 100/100, 6 trường
  có mặt 100/100 kèm field_sources, raw_trace có ở 100/100.
- Trường không rỗng: plan_steps 100/100, synthesis_prompt 99/100 (câu 27
  status not_supported_lang, 0 lời gọi LLM, đáp án None, rinfo ghi rõ),
  nhưng extracted_entities 0/100, clue_queries 0/100, graph_paths 0/100,
  retrieved_documents 0/100.
- Nguyên nhân: hàm trích tìm module theo tên dự đoán
  (entities_extractor, get_cluequeries, knowledge_retriever) trong khi cây
  trace thật dùng prepare_searchqueries (99/100 câu) và traverse_kg
  (92/100 câu). Trường rỗng do lệch tên module, không phải zero_entities,
  và rinfo không giải thích trường rỗng như quy tắc cổng yêu cầu.
- raw_trace không cứu được đầy đủ: serializer cắt ở depth > 14, lưu repr
  tối đa 500 ký tự (1.628 nút bị cắt). QueryInfo/entities còn thấy trong
  repr ở 93/100 câu nhưng bị cắt cụt; Triplet không xuất hiện trong
  raw_trace đã serialize nên graph_paths và retrieved_documents không
  trích lại được từ gói kết quả này.

Kết luận: phần đồ thị đóng băng và QA của E1.2 xong và kiểm chứng được;
phần trace 6 trường chưa xong. Không chạy E1.4. Việc còn lại là sửa hàm
trích theo tên module thật (prepare_searchqueries, traverse_kg) và bỏ cắt
depth của serializer, rồi chạy lại QA trên đồ thị đóng băng; chạy lại toàn
bộ notebook sẽ Memorize lại và cho graph_sha256 mới.

## Biểu đồ W&B

Panel thật xuất từ run gqm9qrfa, lưu local ở `01-personalai-2.0/hinh-anh/`:
E12_qa_contains_gold_cum.png, E12_qa_em_cum.png,
E12_qa_latency_mean_cum.png, E12_memorize_docs_done.png. Connector GitHub
chỉ đẩy UTF-8 nên ảnh chưa lên GitHub, cần tải lên bằng giao diện web
hoặc git như các panel GRPO trước đây.
