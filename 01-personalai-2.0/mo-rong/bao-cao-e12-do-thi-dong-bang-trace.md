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

- 100/100 câu có bản ghi kết quả, `n_error` 0 nghĩa là không có exception,
  không phải câu nào cũng có đáp án: status success 88, zero_entities 9,
  not_supported_lang 3 (qa_idx 27, 59, 72); 12/100 đáp án `None`, 88/100
  câu có đáp án. contains_gold 53/100, EM 4/100, latency trung bình
  35,995 giây/câu (summary làm tròn 36,0), tối đa 141,9 giây. Tính lại độc
  lập từ qa_results.jsonl cho cùng 53/100, 4/100, 35,995 giây sau khi sửa
  lỗi hàm đo ở mục dưới. W&B: qa/contains_gold_cum 0,55 (giá trị đã log,
  mang cùng lỗi đếm thừa 2 câu), qa/em_cum 0,04, qa/latency_mean_cum
  35,995, qa/error 0.
- So với P2 (contains_gold 52/100, EM 3/100, latency 34,9 giây): đồ thị
  xây lại mỗi lượt nên đây không phải so sánh một biến; không kết luận
  hơn kém từ chênh 1 câu. Cùng lỗi hàm đo này dính P2 (câu 33 đáp án
  `<|NotEnoughtInfo|>`, sửa 53 xuống 52) và P3a (câu 59 đáp án `None`, sửa
  48 xuống 47); bộ ba P2/P3a/P3b sửa thành 52/47/49, thứ tự
  P2 > P3b > P3a không đổi, chênh tắt plan enhancement là 5 điểm và đổi
  NR sang WC là 3 điểm.
- Mẫu chấm tay bất đồng: 70 câu (`du-lieu-e12/hand_audit_sample.jsonl`).
  Quy tắc chọn trong notebook E1.2 cell 12: câu có EM khác contains_gold,
  hoặc đáp án rỗng, `None` hay chứa `<|NotEnoughtInfo|>`; áp lại quy tắc
  cho đúng 70 câu trong file, và tập câu không đổi khi dùng nhãn
  contains_gold đã sửa. Mẫu đã chấm tay, đúng 49/70: nhãn contains_gold
  thô trong mẫu 51/70 gồm 2 dương tính giả ở câu 33 (đáp án
  `<|NotEnoughtInfo|>`) và câu 59 (đáp án `None`), đáp án vàng của cả hai
  là "no", là chuỗi con của token và của "None" nên hàm đo tính nhầm là
  chứa đáp án; âm tính giả trong mẫu 0. Nhãn contains_gold trong
  hand_audit_sample.jsonl đã sửa theo hàm đo loại đáp án `None`, rỗng và
  `<|NotEnoughtInfo|>` (49/70 true); `hand_verdict` từng câu vẫn là null
  và bảng phán quyết tay từng câu không còn trong gói kết quả local lẫn
  repo, chỉ còn số tổng 49/70 ở báo cáo này, không đối chiếu lại được
  từng câu từ repo. contains_gold toàn bộ sửa từ 55/100 xuống 53/100.
  Judge phụ thứ tự A, chưa chạy trong E1.2.
- Đỉnh episodic 199 so với Memorize 200/200: đếm từ nodes.jsonl trong gói
  Output local được 199 đỉnh episodic với 199 tiêu đề và 199 str_id duy
  nhất. Danh sách tiêu đề của pool 200 tài liệu không nằm trong repo nên
  chưa xác định được tài liệu nào trùng hoặc không sinh đỉnh episodic;
  không suy diễn thêm. Số 199 ở W&B memorize/docs_done là bước log cuối
  như đã ghi ở trên, khác cơ chế với số đỉnh episodic.

## Cổng trace: chưa đạt đầy đủ

summary.json đã sửa: `gate_pass` false và `gate_pass_content` false kèm lý
do 4/6 trường trích rỗng; bản summary gốc ghi gate_pass true theo tiêu chí
trường có mặt. Kiểm chứng nội dung cho thấy cổng chưa đạt đầy đủ:

- trace_e12.jsonl đủ 100 bản ghi, graph_sha256 khớp cả 100/100, 6 trường
  có mặt 100/100 kèm field_sources, raw_trace có ở 100/100.
- Trường không rỗng: plan_steps 100/100, synthesis_prompt 99/100 (câu 27
  status not_supported_lang, 0 lời gọi LLM, đáp án None, rinfo ghi rõ),
  nhưng extracted_entities 0/100, clue_queries 0/100, graph_paths 0/100,
  retrieved_documents 0/100. Trường `trace_fields_present` trong
  qa_results.jsonl và hand_audit_sample.jsonl thực chất ghi trường không
  rỗng, khớp bảng field_nonempty_of_100 của summary, không phải
  field_present_of_100 (6 trường đều 100); định nghĩa này cũng ghi trong
  summary.json.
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

## E1.2 rerun - cổng trace đạt

Notebook Kaggle private `personalai-e12-rerun-trace` Version 1,
GPU T4 x2, chạy 9.465,5 giây (2 giờ 37 phút 45 giây), thành công.
W&B project `personalai-2.0`, run `E1.2-rerun-frozen-graph-trace`
(id `2qkcp5o3`), Finished, runtime 2 giờ 37 phút 9 giây.
Cấu hình P2 như Version 1: pool 200 tài liệu, 100 câu, plan bật,
BS+NR, max_paths 18, filter 50, clue-query 8, seed 42,
temperature 0, qwen2.5:7b, multilingual-e5-large.

- Memorize 200/200 tài liệu, 76,26 phút, 2,623 tài liệu/phút,
  exit_code 0. W&B memorize/docs_done hiển thị 199 ở bước log cuối.
- Đồ thị `hotpotqa_e12_frozen_100q`: 5.376 đỉnh (object 3.460,
  hyper 1.717, episodic 199), 13.331 cạnh (simple 1.963, hyper
  5.508, episodic 5.860), mean_degree 4,9594, max_degree 101,
  isolated_nodes 0. graph_sha256
  `218ea563ed0b2b4602d5bb5ded16aa7a4b2e66db633800d3efbcac8772d152e7`.
  Kiểm chứng độc lập trên gói Output tải về
  (`pai-e12-rerun-results.tgz`): nodes.jsonl 5.376 dòng, SHA-256
  `b7c41f74dcf99a5124d6becdf6463f8b7d801c8040580c7acf7b20ac7960f093`;
  edges.jsonl 13.331 dòng, SHA-256
  `7b4f5241473c984dc665742eaef9fd259a6aa9847a1791856d861bf5298960cd`;
  cả hai khớp graph_manifest.json. trace_e12.jsonl đủ 100 bản ghi,
  graph_sha256 khớp 100/100, raw_trace không rỗng 100/100.
  trace_e12.jsonl (295 MB) giữ ở Kaggle Output và bản local, không
  đẩy GitHub; summary, kết quả từng câu, mẫu chấm tay, manifest,
  thống kê và bảng đỉnh/cạnh ở `du-lieu-e12-rerun/`.
- QA 100 câu: n_error 0, contains_gold 55/100, EM 3/100, latency
  trung bình 39,098 giây/câu (summary làm tròn 39,1), tối đa
  197,7 giây. Tính lại độc lập từ qa_results.jsonl/trace_e12.jsonl
  cho cùng số. Memorize lại cho graph_sha256 mới nên số QA không
  so trực tiếp với Version 1 (53/100, EM 4/100) như một biến.
  Mẫu chấm tay bất đồng: 73 câu
  (`du-lieu-e12-rerun/hand_audit_sample.jsonl`), chưa chấm tay.
- Trường trace không rỗng: plan_steps 100/100,
  extracted_entities 93/100, clue_queries 93/100, graph_paths
  92/100, retrieved_documents 92/100, synthesis_prompt 99/100.
  gate_pass true, gate_pass_content true, mọi gate_checks true
  (plan_steps và synthesis_prompt từ 95/100; extracted_entities và
  clue_queries từ 85/100; graph_paths và retrieved_documents từ
  90% câu success, n_success_rinfo 87; raw_trace đủ 100).
  Khói thử trace 3 câu đạt trước khi chạy phần còn lại.
- Lỗi không chết trong lượt chạy: AttributeError
  `Neo4jGraphConnector.execute_query` ở bước kiểm tra đồ thị và
  tee securityadmin_demo.sh Permission denied ở setup; kernel chạy
  tiếp, qa/error 0.

Kết luận: cổng nội dung trace E1.2 đạt. Bước kế tiếp theo plan là
E1.3 chuẩn hóa thực thể trên đồ thị đóng băng graph_sha256 trên,
cổng precision gộp mẫu chấm tay từ 0,9.

## Biểu đồ W&B E1.2 rerun

Panel thật xuất PNG từ run 2qkcp5o3, lưu local ở
`01-personalai-2.0/hinh-anh/`: E12rerun_memorize_docs_done.png,
E12rerun_qa_contains_gold_cum.png, E12rerun_qa_em_cum.png,
E12rerun_qa_latency_mean_cum.png, E12rerun_trace_fields_nonempty.png,
E12rerun_trace_n_graph_paths.png. Connector GitHub chỉ đẩy UTF-8
nên ảnh chưa lên GitHub.
