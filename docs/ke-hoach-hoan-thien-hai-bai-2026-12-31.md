# Kế hoạch hoàn thiện hai bài - 31/12/2026

Thứ tự cứng: làm hết mở rộng Bài 1 PersonalAI 2.0 mới tới mở rộng Bài 2
TKG-Thinker. Trong từng bài, việc là điều kiện của việc sau làm trước.
Không soạn thư gửi thầy. Làm tuần tự theo plan, kết quả có ý nghĩa
push lên GitHub repo khoa-luan-thay-thuy đến khi xong plan; Triệu
feedback sau. Không Modal trừ khi Triệu duyệt riêng sau này. W&B
tracking thật từ logging theo bước, kiểm tra 30 phút một lần khi chạy,
lỗi sửa ngay, cùng một lỗi tối đa 3 lần.

## Hạn mức Kaggle

- Kiểm chứng trực tiếp 22:16 31/12/2026: còn **27 giờ 38 phút / 30 giờ**,
  đã dùng 2 giờ 21 phút. Kaggle không hiển thị thời điểm reset.
- Chừa đệm lỗi 20% mỗi đợt: ngân sách dùng được đợt này khoảng 22 giờ,
  giữ khoảng 5,5 giờ dự phòng.
- Đối chiếu lại quota hiển thị trước mỗi đợt chạy; số trên chỉ đúng tại
  thời điểm kiểm chứng. Tuần sau tính lại theo quota hiển thị khi đó,
  không giả định reset đúng ngày nào.

## Lịch thi, ràng buộc thời gian

- Trí tuệ nhân tạo INT3401: 08:00 12/01/2027.
- Cơ sở HTTT INT3201: 08:00 19/01 hoặc 20/01/2027, ca của Triệu chưa xác nhận.
- Kiến trúc máy tính INT2212: 08:00 22/01/2027.
- Khai phá dữ liệu INT3209E: chưa có ngày.
- Mọi phiên Kaggle chạy nền, không chiếm thời gian ôn. Việc cần đọc tay,
  chấm tay, viết báo cáo xếp ngoài giờ ôn, ưu tiên sau 22/01 nếu sát thi.
  Mốc chốt: báo cáo cuối hai bài + bản tổng hợp xong trước khi Triệu quyết
  định gửi thầy; không tự gửi.

## Bài 1 PersonalAI 2.0

Trạng thái: P1-P3 xong, E1.1 kiểm chứng judge xong (đổi phán quyết
42/300, kappa 0,675; thang chính contains_gold + chấm tay mẫu, judge phụ
thứ tự A). E1.2 Version 1 xong phần đồ thị đóng băng và QA
(contains_gold 53/100, EM 4/100), cổng trace chưa đạt: 4/6 trường trích
rỗng 0/100.

### E1.2 rerun - sửa hàm trích trace, cổng nội dung

- Mục tiêu: trace 6 trường có nội dung thật trên một đồ thị đóng băng.
- Đầu vào: notebook `kaggle-personalai-e12-rerun-trace.ipynb` (19 cell),
  cùng pool 200 tài liệu, 100 câu, cấu hình P2 (BS+NR, plan on,
  max_paths 18, filter 50, clue-query 8, seed 42, temperature 0).
- Thay đổi so Version 1: trích theo module thật `prepare_searchqueries`
  (QueryInfo.entities, clue-query), `traverse_kg`/`knowledge_retriever`
  (list Triplet), không cắt depth khi walk/serialize, contains_gold loại
  None/rỗng/NotEnoughtInfo ngay trong notebook, W&B run
  `E1.2-rerun-frozen-graph-trace`.
- Khói thử sớm: sau Memorize + xuất đồ thị, QA thử 3 câu đầu, in số câu
  có trường không rỗng; 4 trường từng rỗng mà vẫn rỗng cả 3 câu thì dừng
  ngay, xuất `trace_smoke_fail.json` chứa raw_trace 3 câu, không đốt
  tiếp 100 câu.
- Ước GPU: khoảng 2 giờ 20 phút theo số thật Version 1 (8.450,1 giây),
  cộng đệm lỗi thành 2 giờ 50 phút trong ngân sách đợt.
- Cổng nội dung: plan_steps và synthesis_prompt không rỗng từ 95/100;
  extracted_entities và clue_queries từ 85/100 (thiếu hợp lệ ở
  zero_entities); graph_paths và retrieved_documents không rỗng ở tối
  thiểu 90% câu status success; graph_sha256 khớp 100/100; raw_trace đủ
  100. `gate_pass` chỉ true khi đạt cổng nội dung, kèm `gate_checks` và
  `gate_fail_reasons`.
- Output: summary.json, trace_e12.jsonl, qa_results.jsonl,
  hand_audit_sample.jsonl, frozen_graph nodes/edges/manifest/stats,
  gói `pai-e12-rerun-results.tgz` lưu local.
- Biểu đồ W&B: memorize docs_done, QA contains_gold/EM/latency tích lũy,
  trace fields_nonempty, n_graph_paths theo câu.
- Rủi ro: Memorize lại cho graph_sha256 mới, không so trực tiếp số QA với
  Version 1 như một biến; retrieved_documents phụ thuộc triplet có nút
  episodic/hyper hay không, cổng 90% câu success có thể trượt vì lý do
  này, khi đó đọc phân bố loại nút trước khi kết luận hàm trích sai.

### E1.3 Chuẩn hóa thực thể

- Mục tiêu: gộp thực thể trùng trên đồ thị đóng băng E1.2, đo được trước/sau.
- Đầu vào: nodes/edges của E1.2 rerun, embedding e5, chặn ứng viên theo
  tên chuẩn hóa, đối sánh cặp, ngưỡng gộp là biến thí nghiệm.
- Cấu hình: thử 2-3 ngưỡng, mẫu cặp gộp chấm tay tối thiểu 100 cặp.
- Ước GPU Kaggle: 2-4 giờ embedding/đối sánh, còn lại CPU local.
- Cổng: precision gộp trên mẫu chấm tay từ 0,9 mới gộp hàng loạt; dưới
  ngưỡng thì tăng ngưỡng, không gộp. Số đỉnh/cạnh trước-sau đo được.
- Output: bảng ánh xạ gộp, đồ thị đã chuẩn hóa kèm hash riêng, báo cáo
  precision theo ngưỡng. Biểu đồ W&B: precision theo ngưỡng, số đỉnh/cạnh.
- Rủi ro: gộp sai làm mất thông tin, precision cao nhưng recall thấp thì
  E1.4 không có tín hiệu; báo cả hai chiều.

### E1.4 QA so sánh một biến trên đồ thị đóng băng

- Mục tiêu: đo hiệu quả chuẩn hóa thực thể, một biến duy nhất.
- Đầu vào: đồ thị gốc E1.2 và đồ thị đã chuẩn hóa E1.3, cùng 100 câu,
  cùng cấu hình QA P2, trace 6 trường như E1.2 rerun.
- Ước GPU Kaggle: 2-4 giờ (QA 100 câu khoảng 1 giờ theo latency thật
  36 giây/câu, cộng dựng pipeline và đệm).
- Cổng: paired win/loss, contains_gold, EM, latency, chấm tay mẫu bất
  đồng, judge phụ thứ tự A nếu chạy; báo cả kết quả âm. Chênh trong
  nhiễu n=100 thì không mở E1.6.
- Output: kết quả từng câu hai điều kiện, bảng paired, trace hai điều kiện.
- Biểu đồ W&B: contains_gold/EM/latency tích lũy hai run, fields_nonempty.
- Rủi ro: đồ thị chuẩn hóa phải đóng băng riêng có hash, không trộn với
  đồ thị gốc; cache QA phải tắt hoặc tách khóa theo đồ thị.

### E1.5 PPR reranker hoặc RotatE, chọn một

- Chọn theo chi phí/lợi ích sau E1.4: mặc định PPR kiểu HippoRAG 2
  (CPU, rẻ, gắn trực tiếp vào clue-query/linked_nodes đã có trace);
  RotatE chỉ khi E1.3 cho thấy đồ thị đủ sạch và cần điểm ưu tiên duyệt
  cạnh, chi phí huấn luyện cao hơn.
- Mục tiêu: cải thiện truy hồi bằng chứng trước khi đo QA đầy đủ.
- Ước GPU Kaggle: PPR 0-1 giờ (CPU chính), RotatE 3-6 giờ.
- Cổng: recall supporting facts, both@2, both@5 trên thí điểm cải thiện
  so mốc TF-IDF và truy hồi hiện tại mới chạy QA 100 câu (thêm 2-4 giờ
  như E1.4). Không cải thiện thì dừng, ghi kết quả âm.
- Output: bảng recall theo cấu hình, cấu hình reranker đóng băng.
- Biểu đồ W&B: recall theo bước/cấu hình, latency truy hồi.
- Rủi ro: supporting facts của HotpotQA phải khớp đúng pool 200, không
  rò đáp án vàng vào reranker.

### E1.6 Mở mẫu, chỉ khi có tín hiệu

- Điều kiện mở: E1.4 hoặc E1.5 có chênh ngoài nhiễu n=100 theo paired
  test hoặc khoảng tin cậy không chứa 0.
- Việc: mở thêm câu hỏi và pool có tài liệu gây nhiễu, cùng pipeline.
- Ước GPU Kaggle: 6-12 giờ, xếp tuần quota riêng, sau kỳ thi nếu cần.
- Cổng: báo số kèm khoảng tin cậy, không kết luận từ chênh vài câu.
- Output: báo cáo mở rộng Bài 1 hoàn chỉnh.

Tổng Bài 1 đợt này (E1.2 rerun + E1.3 + E1.4 + E1.5 PPR): khoảng
7-13 giờ GPU, trong ngân sách dùng được khoảng 22 giờ của hạn mức còn
lại, vẫn chừa đệm. E1.6 và RotatE không nằm trong đợt này.

## Bài 2 TKG-Thinker, sau khi Bài 1 xong

Mốc hiện tại: Tier A 0,270, SFT một lượt 0,470, GRPO 0,500, SFT nhiều
lượt 0,610; after_first và before_last cùng 0,087; neo oracle 859/1.200
quỹ đạo là rò rỉ nhãn, đã ghi thẳng.

### B2.1 Raw từng câu vào local

- Tải Output Kaggle bốn mốc và E2.4 về local, bảng Hits@1 theo loại câu,
  paired test đầy đủ. Ước GPU: 0 giờ. Cổng: số khớp báo cáo đã có.

### B2.2 SFT sửa neo, không rò nhãn

- Quỹ đạo after_first/before_last neo suy từ câu hỏi và observation,
  không dùng thời gian tài liệu chứa đáp án vàng; dạy chọn mốc cực trị.
  Cân bằng loại câu như E2, kiểm tra tay mẫu quỹ đạo, ghi tỉ lệ neo oracle
  phải bằng 0.
- Ước GPU Kaggle: 6-8 giờ (SFT nhiều lượt thật 8 giờ 7 phút gồm đánh
  giá; rút ngắn bằng checkpoint epoch 1 nếu nhịp chậm).
- Cổng: khói thử 20 câu answered từ 16/20, đọc tay đầu ra thô; đánh giá
  200 câu so mốc 0,610, báo riêng after_first/before_last, paired win/loss.
- Biểu đồ W&B: loss, Hits@1 tích lũy, answered, mean_search theo loại câu.
- Rủi ro: bỏ neo oracle có thể làm Hits@1 tụt so 0,610, đó là số thật
  không rò nhãn, báo thẳng không so như cùng điều kiện.

### B2.3 GRPO trên adapter tốt hơn

- Adapter chọn từ B2.2 và adapter nhiều lượt, lấy cái tốt hơn theo cổng.
- Ước GPU Kaggle: khoảng 6,4 giờ theo GRPO thật trước (40 bước,
  301,96 phút huấn luyện cộng đánh giá).
- Cổng: reward theo bước tăng, thoái lui adapter SFT nếu Hits@1 kém hơn,
  paired win/loss, không kết luận ý nghĩa khi khoảng tin cậy chồng nhau.
- Biểu đồ W&B: reward, format, Hits@1 tích lũy.

### B2.4 Ablation một biến

- Chọn một biến: reward hoặc ngân sách công cụ, lượt rút ngắn.
- Ước GPU Kaggle: 3-4 giờ một biến. Cổng: đọc xu hướng hành vi công cụ,
  không kết luận từ chênh vài câu trên n=200.

### B2.5 Reranker DE/TNTComplEx hoặc CronQuestions, chọn theo cổng

- Reranker nhúng: 2-5 giờ, cổng MRR/Hits@k và tỉ lệ bằng chứng chứa đáp
  án có số trước khi gắn agent. Nối luận án cô Anh.
- CronQuestions: 4-8 giờ, cổng khói thử định dạng đạt mới đánh giá
  chuyển giao.
- Chọn một theo kết quả B2.2-B2.3: lỗi neo còn nặng thì reranker bằng
  chứng trước, agent đã ổn thì CronQuestions kiểm tra chuyển giao.

Tổng Bài 2: khoảng 18-29 giờ GPU tùy ablation và bước cuối, chia theo
tuần quota sau Bài 1, đối chiếu quota trước mỗi đợt, chừa đệm lỗi 20%.

## Mốc báo cáo cuối

1. Báo cáo Bài 1 mở rộng: thang chấm, đồ thị đóng băng + trace, chuẩn hóa
   thực thể, QA một biến, reranker có hoặc không tín hiệu, giới hạn.
2. Báo cáo Bài 2 mở rộng: bốn mốc, sửa neo không rò nhãn, GRPO, ablation,
   bước cuối, giới hạn.
3. Bản tổng hợp hai bài cập nhật: hướng khóa luận, câu hỏi nghiên cứu,
   việc cần xin ý kiến thầy. Không soạn thư, không tự gửi.
4. Panel W&B thật trích lưu local kèm báo cáo; số chưa chạy ghi chưa có số.
