# Hướng mở rộng hai bài và lộ trình thực hiện

Ngày lập: 20/12/2026. Phạm vi: tài liệu trích dẫn, nối tiếp và liên quan
trực tiếp tới PersonalAI 2.0 và TKG-Thinker; đánh giá hướng mở rộng;
lộ trình từng bài trên Kaggle/Colab miễn phí, chi phí 0 đồng, không Modal.
Chưa chạy thực nghiệm mở rộng nào trong tài liệu này, mọi số dự kiến ghi
là ước tính.

Số mốc đã đo, dùng làm căn cứ chọn hướng:

- PersonalAI 2.0, 100 câu HotpotQA, pool 200 tài liệu vàng: điểm chấm
  tay câu bất đồng P2 59, P3a 56, P3b 57; contains_gold 52/47/49; 24-27/100 câu
  không sinh đáp án nội dung; judge tự chấm sai 23 dương tính giả và 18
  âm tính giả trong 67 câu bất đồng; baseline TF-IDF recall@5 0,975.
- TKG-Thinker, 200 câu MULTITQ: mô hình nền Hits@1 0,270, SFT harness sửa
  0,470, GRPO 0,500, answered 128/200 lên 200/200, mean_search 1,0 ở hai
  mốc huấn luyện; câu thứ tự thời gian mô hình nền after_first 0/23,
  before_last 1/23.

## 1. Trạng thái trích dẫn của hai bài gốc

- PersonalAI 2.0: Menschikov và cộng sự, arXiv:2605.13481, bản v5
  06/11/2026, preprint. Chưa ghi nhận công trình nào trích dẫn ngược
  bài này trong phạm vi tài liệu đã đọc đợt kiểm chứng 20/12/2026, đợt
  này chưa kèm danh sách nơi tìm và truy vấn đã dùng nên chưa kết luận
  được là không tồn tại; các tài liệu ở mục 2 đều ra trước
  và là tài liệu bài này trích hoặc baseline bài này so sánh.
- TKG-Thinker: Jiang và cộng sự, arXiv:2602.05818, EMNLP 2026 trang
  3512-3533, DOI 10.18653/2026.emnlp-main.152. Chưa ghi nhận công trình
  trích dẫn ngược đã công bố chính thức trong phạm vi tài liệu đã đọc
  đợt kiểm chứng 20/12/2026, cùng giới hạn phương pháp như trên;
  Temp-R1 (arXiv:2601.18296) ra
  trước khoảng hai tuần, là đối thủ trực tiếp cùng bài toán, không phải
  công trình nối tiếp.

Kết luận: hướng mở rộng dựa trên tài liệu nền, baseline và đối thủ trực
tiếp của hai bài, không dựa trên chuỗi trích dẫn ngược chưa tồn tại.

## 2. Tài liệu liên quan PersonalAI 2.0

| Tài liệu | Năm, nơi công bố | Mã | Liên hệ cụ thể |
| --- | --- | --- | --- |
| Graph Retrieval-Augmented Generation: A Survey - Peng và cộng sự | 2025, ACM Trans. Inf. Syst. | arXiv:2408.08921, DOI 10.1145/3777378 | Khung phân loại indexing, retrieval, generation để đặt plan, clue-query, traversal của PersonalAI vào bản đồ GraphRAG |
| From Local to Global: A Graph RAG Approach to Query-Focused Summarization - Edge và cộng sự | 2024, arXiv | arXiv:2404.16130 | GraphRAG Microsoft, community summary theo cụm Leiden, đối trọng truy hồi toàn cục với duyệt theo kế hoạch |
| From RAG to Memory: Non-Parametric Continual Learning for Large Language Models (HippoRAG 2) - Gutiérrez và cộng sự | 2025, ICML | arXiv:2502.14802 | Baseline mạnh của bài gốc, Personalized PageRank trên đồ thị OpenIE, ứng viên reranker sau duyệt |
| LightRAG: Simple and Fast Retrieval-Augmented Generation - Guo và cộng sự | 2025, Findings of EMNLP | arXiv:2410.05779, DOI 10.18653/v1/2025.findings-emnlp.568 | Truy hồi hai mức thực thể và chủ đề, baseline chi phí thấp, ứng viên tách clue-query hai mức |
| RAPTOR: Recursive Abstractive Processing for Tree-Organized Retrieval - Sarthi và cộng sự | 2024, ICLR | arXiv:2401.18059 | Cây tóm tắt đệ quy, bổ sung tầng tóm tắt mà đồ thị bộ ba thiếu |
| Extract, Define, Canonicalize: An LLM-based Framework for Knowledge Graph Construction (EDC) - Zhang, Soh | 2024, EMNLP | arXiv:2404.03868, DOI 10.18653/v1/2024.emnlp-main.548 | Chuẩn hóa thực thể và quan hệ đồng nghĩa, đánh đúng hạn chế đồ thị nhân bản bộ ba đồng nghĩa |
| Deep Entity Matching with Pre-Trained Language Models (Ditto) - Li và cộng sự | 2021, PVLDB | arXiv:2004.00584, DOI 10.14778/3421424.3421431 | Đối sánh thực thể bằng mô hình ngôn ngữ tiền huấn luyện, nền cho chống trùng lặp đỉnh đồ thị |
| RotatE: Knowledge Graph Embedding by Relational Rotation in Complex Space - Sun và cộng sự | 2019, ICLR | arXiv:1902.10197 | Dự đoán liên kết thiếu, ứng viên điểm ưu tiên xếp hạng đỉnh kề khi duyệt |
| Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena - Zheng và cộng sự | 2023, NeurIPS Datasets and Benchmarks | arXiv:2306.05685 | Nền phương pháp judge, cảnh báo thiên lệch vị trí, độ dài, tự ưu ái |
| Large Language Models are not Fair Evaluators - Wang và cộng sự | 2024, ACL | arXiv:2305.17926 | Thiên lệch vị trí của judge, hiệu chuẩn chấm cả hai thứ tự |
| ReAct: Synergizing Reasoning and Acting in Language Models - Yao và cộng sự | 2023, ICLR | arXiv:2210.03629 | Vòng suy nghĩ, hành động, quan sát, gốc của cơ chế điều chỉnh kế hoạch |
| Plan-and-Solve Prompting - Wang và cộng sự | 2023, ACL | arXiv:2305.04091, DOI 10.18653/v1/2023.acl-long.147 | Kế hoạch tĩnh rồi thực thi, baseline tách đóng góp kế hoạch khỏi đóng góp duyệt đồ thị |
| HotpotQA - Yang và cộng sự | 2018, EMNLP | arXiv:1809.09600 | Benchmark đa bước kèm supporting facts, thước đo truy hồi theo bước |

## 3. Tài liệu liên quan TKG-Thinker

| Tài liệu | Năm, nơi công bố | Mã | Liên hệ cụ thể |
| --- | --- | --- | --- |
| Multi-granularity Temporal Question Answering over Knowledge Graphs (MULTITQ) - Chen, Liao, Zhao | 2023, ACL | DOI 10.18653/v1/2023.acl-long.637 | Benchmark chính, bộ bốn thực thể, quan hệ, thực thể, thời gian trên ICEWS |
| Question Answering Over Temporal Knowledge Graphs (CronQuestions) - Saxena, Chakrabarti, Talukdar | 2021, ACL-IJCNLP | arXiv:2106.01515, DOI 10.18653/v1/2021.acl-long.520 | Benchmark thứ hai, khoảng thời gian thay mốc thời gian, thước đo chuyển giao |
| Diachronic Embedding for Temporal Knowledge Graph Completion - Goel và cộng sự | 2020, AAAI | DOI 10.1609/aaai.v34i04.5815 | Nhúng thực thể là hàm của thời gian, ứng viên chấm điểm và xếp hạng lại bằng chứng |
| Tensor Decompositions for Temporal Knowledge Base Completion (TComplEx, TNTComplEx) - Lacroix, Obozinski, Usunier | 2020, ICLR | arXiv:2004.04926 | Hoàn thiện đồ thị thời gian bằng phân rã tensor, baseline nhúng rẻ |
| RotatE - Sun và cộng sự | 2019, ICLR | arXiv:1902.10197 | Nhúng đồ thị tĩnh, nền gắn hàm thời gian thành DE-RotatE |
| DeepSeekMath: Pushing the Limits of Mathematical Reasoning in Open Language Models - Shao và cộng sự | 2024, arXiv | arXiv:2402.03300 | Nguồn gốc GRPO, lợi thế chuẩn hóa trong nhóm mẫu, bỏ mạng critic |
| Search-R1: Training LLMs to Reason and Leverage Search Engines with Reinforcement Learning - Jin và cộng sự | 2025, COLM | arXiv:2503.09516 | Agent học tăng cường tìm kiếm nhiều lượt, che token truy hồi khỏi loss |
| Efficient and Transferable Agentic Knowledge Graph RAG via Reinforcement Learning (KG-R1) - Lin và cộng sự | 2025-2026, arXiv | arXiv:2509.26383 | Agent đồ thị tĩnh học bằng GRPO, hiệu quả token và chuyển giao đồ thị. Bản v4 từng rút vì số chính sai, chỉ dùng số bản v5 kèm ghi phiên bản |
| ReAct - Yao và cộng sự | 2023, ICLR | arXiv:2210.03629 | Khung hành động quan sát mà SFT cài vào mô hình |
| ToRL: Scaling Tool-Integrated RL - Li, Zou, Liu | 2025, arXiv | arXiv:2503.23383 | Học tăng cường dùng công cụ không SFT trước, đối chứng tính bắt buộc của khởi động SFT |
| STaR: Bootstrapping Reasoning With Reasoning - Zelikman và cộng sự | 2022, NeurIPS | arXiv:2203.14465 | Quỹ đạo tự sinh, lọc theo đáp án đúng, thay teacher trả phí |
| Temp-R1: A Unified Autonomous Agent for Complex Temporal KGQA via Reverse Curriculum Reinforcement Learning - Gong và cộng sự | 2026, ACL theo ghi chú arXiv | arXiv:2601.18296 | Đối thủ trực tiếp, chương trình học ngược câu khó trước, hành động lập kế hoạch, lọc, xếp hạng |

## 4. Đánh giá hướng mở rộng PersonalAI 2.0

Xếp hạng theo giá trị khóa luận, chi phí GPU miễn phí và mức độ số mốc
hiện có đỡ được giả thuyết.

### Ưu tiên 1 - Kiểm chứng judge và thang chấm

- Giả thuyết: một phần chênh lệch cấu hình hiện tại là nhiễu thang chấm,
  judge tự chấm sai hai chiều 41/67 câu bất đồng.
- Thước đo (kế hoạch gốc): chấm lại đầu ra sẵn có theo cặp hai thứ tự,
  tỉ lệ đổi phán quyết, Cohen kappa với chấm tay, khoảng Wilson, paired
  win/loss. Kết quả đã báo: kappa A-B 0,675 giữa hai thứ tự prompt và
  tỉ lệ đổi phán quyết 42/300; kappa với chấm tay và khoảng Wilson
  chưa làm.
- Dữ liệu: đầu ra từng câu P2, P3a, P3b đã có trong repo, không chạy
  lại pipeline.
- Khả thi (kế hoạch gốc): CPU và một phiên Kaggle ngắn, ước tính dưới
  2 giờ. Thực tế chạy trên Modal T4, Qwen2.5-7B-Instruct 4-bit NF4,
  thời gian hàm khoảng 2,5 phút.
- Rủi ro: thấp. Giá trị: bảo vệ mọi kết luận chất lượng, điều kiện trước
  mọi mở rộng khác.
- Trạng thái: đã xong 21/12/2026, đổi phán quyết 42/300 = 14,0%,
  kappa A-B 0,675; thang chính đổi sang contains_gold kèm chấm tay
  mẫu bất đồng, judge báo phụ thứ tự prompt cố định A.

### Ưu tiên 2 - Chuẩn hóa thực thể, chống trùng lặp, hoàn thiện đồ thị

- Giả thuyết: đồ thị dựng từ tài liệu rời và nhân bản thực thể đồng
  nghĩa làm duyệt trượt bằng chứng, góp phần vào 24-27/100 câu không
  sinh đáp án dù pool chứa tài liệu vàng.
- Phương pháp: EDC canonicalization sau Memorize, đối sánh thực thể kiểu
  Ditto với chặn ứng viên bằng embedding, hoặc dự đoán liên kết RotatE
  làm điểm ưu tiên duyệt. Liên kết dự đoán ghi nhãn suy diễn, không ghi
  thành dữ kiện.
- Thước đo: số đỉnh và cạnh trước sau, tỉ lệ liên kết thêm được dùng
  trong trace, contains_gold kèm chấm tay mẫu bất đồng, judge phụ
  thứ tự prompt cố định A, paired win/loss cùng 100
  câu, độ trễ.
- Dữ liệu: pool 200 tài liệu và đồ thị đã dựng, mở rộng pool theo ngân
  sách sau khi thí điểm đạt cổng.
- Khả thi: nhúng và RotatE nhẹ, một lượt hỏi đáp 100 câu khoảng 1-2 giờ
  GPU theo số đo P2/P3.
- Rủi ro: gộp nhầm thực thể, liên kết dự đoán sai gây hại. Ngưỡng chấp
  nhận là biến thí nghiệm, báo cả hai chiều.
- Giá trị: nối luận án hoàn thiện đồ thị của cô Anh với hệ hỏi đáp, hướng
  chính đã đề xuất trong bản tổng hợp.

### Ưu tiên 3 - Reranker đồ thị và truy hồi hai mức

- Giả thuyết: Personalized PageRank kiểu HippoRAG 2 hoặc clue-query hai
  mức kiểu LightRAG xếp bằng chứng đúng cao hơn duyệt hiện tại với ít
  lượt gọi mô hình hơn.
- Thước đo: recall supporting facts theo HotpotQA, both@2, both@5,
  contains_gold, số lượt gọi mô hình mỗi câu, độ trễ.
- Khả thi: chạy trên đồ thị có sẵn, không dựng lại, ước tính 2-4 giờ.
- Rủi ro: trung bình, khác biệt nhỏ nằm trong nhiễu n=100. Mở mẫu đánh
  giá trước khi kết luận.

### Ưu tiên 4 - Tách đóng góp kế hoạch

- Giả thuyết: kế hoạch động chỉ hơn kế hoạch tĩnh ở câu cần điều chỉnh
  sau quan sát trung gian.
- Phương pháp: ba điều kiện cùng đồ thị, cùng ngữ cảnh truy hồi: không
  kế hoạch, Plan-and-Solve tĩnh, plan enhancement động.
- Thước đo: chất lượng theo số bước, độ trễ, số lượt gọi mô hình.
- Khả thi: ước tính 3-6 giờ GPU. Rủi ro: đồ thị dựng lại mỗi lượt phá
  tính một biến, cần đóng băng đồ thị dùng chung.

Không ưu tiên: community summary toàn cục kiểu GraphRAG và cây tóm tắt
RAPTOR ở quy mô này. Chi phí tóm tắt cao, câu hỏi HotpotQA là câu hỏi
cục bộ hai bước, lệch bài toán.

## 5. Đánh giá hướng mở rộng TKG-Thinker

### Ưu tiên 1 - Quỹ đạo nhiều lượt đủ công cụ thời gian

- Giả thuyết: quỹ đạo một lượt search_time cố định gây mean_search 1,0
  và yếu ở câu thứ tự thời gian; quỹ đạo nhiều lượt dùng đủ năm công cụ
  cải thiện after_first và before_last.
- Phương pháp: dựng quỹ đạo tự động từ đáp án vàng tập train theo kiểu
  STaR, lọc định dạng và đáp án đúng, cân bằng loại câu hỏi, SFT QLoRA
  như tầng B, khói thử 20 câu lưu đầu ra thô trước đánh giá đầy đủ.
- Thước đo: Hits@1 toàn mẫu và riêng after_first, before_last, answered,
  mean_search, phân bố công cụ, paired win/loss với mốc SFT 0,470.
- Khả thi: một phiên SFT và đánh giá theo số đo tầng B, ước tính 8-12
  giờ GPU miễn phí.
- Rủi ro: quỹ đạo mẫu tự dựng vẫn hẹp hơn quỹ đạo teacher. Ghi nhãn độ
  lệch, không so trực tiếp 0,855 của bài báo.
- Giá trị: đánh đúng điểm yếu đo được, dùng lại adapter, harness, cổng.

### Ưu tiên 2 - Ablation reward, che token truy hồi, ngân sách công cụ

- Giả thuyết: reward truy hồi và che token quan sát quyết định agent học
  chọn bằng chứng hay học định dạng; giới hạn lượt gọi công cụ đổi chất
  lượng theo đường cong đo được.
- Phương pháp: GRPO ngắn tắt từng thành phần reward, kiểm tra che token
  quan sát, ngân sách công cụ tối đa 1, 2, 3 lượt.
- Thước đo: reward theo bước, Hits@1, answered, mean_search, token mỗi
  câu.
- Khả thi: mỗi ablation một lượt GRPO ngắn, ước tính 3-6 giờ một lượt.
- Rủi ro: chênh lệch nhỏ dưới nhiễu mẫu 200 câu. Ưu tiên đọc xu hướng
  reward và hành vi công cụ, không kết luận ý nghĩa từ chênh vài câu.

### Ưu tiên 3 - Điểm hoàn thiện đồ thị thời gian làm xếp hạng lại

- Giả thuyết: điểm dự đoán liên kết của DE hoặc TNTComplEx xếp bằng
  chứng đúng khoảng thời gian cao hơn thứ tự retriever văn bản.
- Phương pháp: huấn luyện nhúng trên ICEWS14 hoặc tập con corpus MULTITQ,
  dùng điểm làm reranker cho kết quả công cụ trả về hoặc thành phần
  reward phụ.
- Thước đo: MRR, Hits@k của mô hình nhúng; tỉ lệ bằng chứng chứa đáp án;
  Hits@1 cuối cùng mẫu 200 câu.
- Khả thi: nhúng nhẹ, ước tính 1-3 giờ, phần lớn CPU hoặc một T4.
- Rủi ro: lệch phân phối giữa tập nhúng và câu hỏi. Giá trị: nối chương
  thời gian của luận án cô Anh, ít trùng Temp-R1 nhất.

### Ưu tiên 4 - Chương trình học ngược và chuyển giao tập dữ liệu

- Giả thuyết: huấn luyện câu khó trước kiểu Temp-R1 cải thiện nhóm câu
  phức tạp; agent học trên MULTITQ chuyển giao được sang CronQuestions.
- Phương pháp: GRPO thứ tự khó trước so trộn ngẫu nhiên; đánh giá không
  huấn luyện thêm trên mẫu CronQuestions cùng cỡ.
- Thước đo: Hits@1 nhóm phức tạp, Hits@1 chuyển giao, answered.
- Khả thi: ước tính 4-8 giờ. Rủi ro: khác biểu diễn khoảng thời gian làm
  chuyển giao trượt định dạng, cần khói thử định dạng riêng.

Không ưu tiên: học tăng cường không SFT kiểu ToRL ở quy mô này. Ablation
bỏ SFT của bài báo tụt mạnh ở câu thứ tự thời gian, ngân sách miễn phí
không đủ bù khởi động lạnh.

## 6. Lộ trình PersonalAI 2.0

| Giai đoạn | Việc | Công nghệ | Thời gian ước tính | Cổng dừng |
| --- | --- | --- | --- | --- |
| E1.1 | Kiểm chứng judge: đã xong 21/12/2026 trên Modal T4, đổi phán quyết 42/300 = 14,0%, kappa A-B 0,675, thang chính đổi sang contains_gold kèm chấm tay mẫu bất đồng, judge báo phụ thứ tự A | Python, Qwen2.5 7B 4-bit, dữ liệu từng câu trong repo | Đã chạy, thời gian hàm khoảng 2,5 phút | Đã đạt cổng báo cáo thang chấm; judge không dùng làm thang chính đơn độc |
| E1.2 | Đóng băng đồ thị dùng chung, trace đầy đủ từng bước, thống kê đồ thị. Trạng thái: đồ thị đóng băng và QA 100 câu đã xong, cổng trace chưa đạt đầy đủ (4/6 trường trích rỗng), chưa chạy E1.4; báo cáo `01-personalai-2.0/mo-rong/bao-cao-e12-do-thi-dong-bang-trace.md` | Neo4j, Qdrant, OpenSearch, MongoDB, Redis, Ollama, W&B | 3-5 giờ (kế hoạch gốc) | Trace đủ kế hoạch, clue-query, đường đi, tài liệu, prompt cho 100 câu; chưa đạt, không chạy E1.4 |
| E1.3 | Chuẩn hóa thực thể và chống trùng lặp, ngưỡng là biến thí nghiệm | Embedding e5, đối sánh cặp, EDC canonicalization, Neo4j | 4-8 giờ | Precision gộp trên mẫu chấm tay tối thiểu 0,9, đồ thị thu nhỏ đo được |
| E1.4 | Hỏi đáp đồ thị gốc so đồ thị đã chuẩn hóa, cùng 100 câu | Pipeline PersonalAI, W&B, judge phụ thứ tự A kèm contains_gold và chấm tay mẫu bất đồng | 2-4 giờ GPU | Paired win/loss và khoảng tin cậy báo đủ hai chiều, kể cả kết quả âm |
| E1.5 | RotatE làm điểm ưu tiên duyệt hoặc PPR reranker, chọn một | PyTorch, RotatE hoặc Personalized PageRank, FAISS | 3-6 giờ | Recall supporting facts cải thiện trên mẫu thí điểm mới mở hỏi đáp đầy đủ |
| E1.6 | Mở mẫu đánh giá và pool tài liệu gây nhiễu, báo cáo mở rộng | Kaggle T4 x2, HotpotQA, W&B | 6-12 giờ GPU | Chỉ mở khi E1.4 hoặc E1.5 có tín hiệu ngoài nhiễu |

Tổng ước tính: 19-37 giờ, trong đó GPU khoảng 11-22 giờ. Chi phí 0 đồng.

## 7. Lộ trình TKG-Thinker

| Giai đoạn | Việc | Công nghệ | Thời gian ước tính | Cổng dừng |
| --- | --- | --- | --- | --- |
| E2.1 | Dữ liệu từng câu ba mốc vào repo, Hits@1 theo loại câu hỏi, kiểm định cặp | Python, dữ liệu Kaggle Output, thống kê cặp | 1-3 giờ | Bảng loại câu hỏi đủ ba mốc, đầu ra thô lưu kèm |
| E2.2 | Dựng quỹ đạo nhiều lượt đủ năm công cụ, cân bằng loại câu hỏi | Python, corpus MULTITQ, retriever e5, FAISS | 3-6 giờ | Quỹ đạo sau lọc tối thiểu 1.200, after_first và before_last đủ mẫu, kiểm tra tay mẫu quỹ đạo |
| E2.3 | SFT QLoRA quỹ đạo mới, khói thử 20 câu, đánh giá 200 câu | Kaggle T4 x2, Qwen2.5-7B 4-bit, PEFT LoRA, W&B | 8-12 giờ GPU | Khói thử answered tối thiểu 16/20, đầu ra thô đọc tay, mới chạy 200 câu |
| E2.4 | GRPO ngắn và ablation reward hoặc ngân sách công cụ, chọn một biến | GRPO tự cài, reward công thức 5-8, W&B | 4-8 giờ GPU | Reward và hành vi công cụ ghi theo bước, thoái lui adapter SFT nếu kém hơn |
| E2.5 | Nhúng DE hoặc TNTComplEx làm reranker bằng chứng | PyTorch, ICEWS14 hoặc tập con MULTITQ | 2-5 giờ | MRR và tỉ lệ bằng chứng chứa đáp án có số trước khi gắn vào agent |
| E2.6 | Chuyển giao CronQuestions hoặc chương trình học ngược, chọn một | Kaggle, CronQuestions, harness định dạng riêng | 4-8 giờ GPU | Khói thử định dạng đạt cổng mới đánh giá chuyển giao |
| E2.7 | Báo cáo mở rộng, bảng ba mốc mở rộng, giới hạn | Markdown, panel W&B thật | 2-4 giờ | Mọi số kèm mẫu, khoảng tin cậy, độ lệch cấu hình |

Tổng ước tính: 24-46 giờ, GPU khoảng 16-28 giờ chia nhiều phiên Kaggle
miễn phí. Chi phí 0 đồng, không Modal.

## 8. Thứ tự làm chung và quyết định cần chốt

1. E1.1 kiểm chứng judge đã xong 21/12/2026 (đổi phán quyết 42/300,
   kappa 0,675); E2.1 dữ liệu từng câu: rẻ, bảo vệ số mốc.
2. Chọn một hướng chính cho khóa luận: E1.3-E1.4 hoàn thiện đồ thị trước
   hỏi đáp sau, hoặc E2.2-E2.3 quỹ đạo thời gian nhiều lượt. Làm trọn
   hướng chính trước, hướng còn lại làm đối chứng hoặc dự phòng.
3. Ablation rẻ E2.4 và reranker E1.5 chỉ mở khi hướng chính qua cổng.
4. Mở mẫu đánh giá là bước cuối, không mở mẫu để cứu kết quả âm ở mẫu
   nhỏ.

Quyết định chờ Triệu và thầy: hướng chính, tập dữ liệu giữ HotpotQA và
MULTITQ hay chuyển miền, ngân sách giờ GPU miễn phí cho giai đoạn mở
rộng, repo giữ public hay chuyển private.

## 9. Quyết định hướng chính, 20/12/2026

Hướng chính duy nhất: **TKG-Thinker, quỹ đạo nhiều lượt đủ năm công cụ
thời gian, cân bằng after_first và before_last, SFT QLoRA, đánh giá cặp
cùng 200 câu** (E2.1-E2.3). PersonalAI chuẩn hóa thực thể và hoàn thiện
đồ thị (E1.3-E1.4) là hướng dự phòng, mở sau khi hướng chính qua cổng
hoặc khi thầy chốt miền ứng dụng PersonalAI.

| Tiêu chí | TKG quỹ đạo nhiều lượt | PersonalAI hoàn thiện đồ thị |
| --- | --- | --- |
| Điểm yếu đã đo | Rõ: mean_search 1,0 ở SFT và GRPO, mô hình nền after_first 0/23, before_last 1/23 | Giả thuyết: 24-27/100 câu không sinh đáp án, chưa tách được nguyên nhân đồ thị, truy hồi, tổng hợp |
| Thước đo | Hits@1 toàn mẫu và theo loại câu, answered, mean_search, phân bố công cụ, paired win/loss với mốc 0,470 và 0,500 | contains_gold kèm chấm tay mẫu bất đồng, judge phụ thứ tự A (E1.1: đổi phán quyết 42/300, kappa 0,675), paired win/loss n=100 |
| Nối ba tài liệu | TKG-Thinker trực tiếp; luận án cô Anh qua pha reranker DE/TNTComplEx E2.5; PersonalAI là đầu xây dựng đồ thị của pipeline | Luận án cô Anh trực tiếp nhất; TKG là đầu khai thác |
| Khả thi GPU miễn phí | Ước tính 8-12 giờ một phiên SFT và đánh giá, dùng lại adapter, harness, cổng khói thử đã chứng minh | Ước tính GPU 11-22 giờ cho E1.2-E1.6, sáu dịch vụ, đồ thị dựng lại mỗi lượt, trace chưa đủ |
| Rủi ro | Quỹ đạo tự dựng hẹp hơn teacher, ghi nhãn độ lệch; rủi ro kĩ thuật thấp vì pipeline đã chạy trọn | Gộp nhầm thực thể, liên kết dự đoán sai, chênh lệch chìm trong nhiễu judge và n=100 |
| Giá trị khóa luận | Mở rộng đúng cơ chế agent của bài báo, kết quả âm hay dương đều đọc được theo loại câu | Giá trị cao nếu tín hiệu thật, nhưng cần đóng băng đồ thị và kiểm chứng judge trước mới kết luận được |

Bước đầu làm ngay, không cần GPU:

1. E2.1: đưa dữ liệu từng câu ba mốc tầng A, SFT, GRPO vào repo;
   Hits@1 theo loại câu hỏi và loại đáp án; kiểm định cặp SFT-GRPO.
2. E2.2 phần CPU: dựng quỹ đạo nhiều lượt từ đáp án vàng tập train, lọc
   định dạng và đáp án đúng, cân bằng after_first và before_last, kiểm
   tra tay mẫu quỹ đạo, đóng băng tập quỹ đạo kèm thống kê phân bố công
   cụ. Cổng: sau lọc tối thiểu 1.200 quỹ đạo.
3. Chuẩn bị notebook SFT và khói thử 20 câu lưu đầu ra thô, kiểm tra cú
   pháp local. Chưa chạy GPU khi hạn mức tuần chưa xác minh trên tài
   khoản.
4. E1.1 kiểm chứng judge đã chạy xong 21/12/2026 trên Modal T4: đổi
   phán quyết 42/300, kappa 0,675, thang chính là contains_gold kèm
   chấm tay mẫu bất đồng.

Cổng hướng chính: khói thử answered tối thiểu 16/20 và đọc tay đầu ra
thô đúng định dạng mới đánh giá 200 câu. Kết quả so cặp với SFT 0,470
và GRPO 0,500, báo riêng after_first và before_last, kèm khoảng Wilson.
Không đạt cổng quỹ đạo hoặc khói thử thì dừng, chuyển dự phòng E1.3-E1.4
sau E1.1 và E1.2.

## 10. Hạn mức miễn phí còn lại, ước lượng 20/12/2026

### Kaggle GPU

Số đo thật từ nhật ký chạy, thời gian phiên GPU T4 x2:

| Phiên | Bắt đầu +07 | Thời lượng |
| --- | --- | --- |
| personalai-p3b | 09:21 19/12 | 8.501,2 giây |
| tkg-tier-b Version 1 | 14:06 19/12 | 390 giây |
| tkg-tier-b Version 2 | 14:20 19/12 | 21.147,2 giây |
| tkg-tier-b-diagnostic | tối 19/12 | 8.395,0 giây |
| tkg-tier-b-grpo | rạng sáng 20/12 | 23.553,9 giây |
| Tổng tuần hiện tại |  | 61.987,3 giây = 17,22 giờ |

Các phiên 18/12 và personalai-p3a kết thúc 02:42 19/12 thuộc tuần
trước, tổng đo được khoảng 6,61 giờ, không tính vào tuần hiện tại.
Căn cứ đặt lại: tài liệu Kaggle ghi hạn mức 30 giờ mỗi tuần hoặc cao
hơn tùy nhu cầu và tài nguyên, đặt lại sáng thứ Bảy 00:00 UTC, tức
07:00 giờ Việt Nam (https://www.kaggle.com/docs/efficient-gpu-usage).
Tuần hiện tại bắt đầu 07:00 19/12/2026, lượt đặt lại tiếp theo 07:00
26/12/2026.

Ước tính còn lại: 30 - 17,22 = **khoảng 12,8 giờ** nếu hạn mức tuần
này đúng 30 giờ. Chưa kiểm chứng được số hạn mức và mức dùng hiển thị
trên tài khoản; phiên tương tác sửa notebook, thời gian chờ gắn GPU và
phiên lỗi ngắn ngoài nhật ký có thể đã trừ thêm. Kế hoạch an toàn:
dành tối đa 10 giờ cho phiên chính tuần này, hoặc chờ đặt lại 26/12
rồi chạy phiên SFT và đánh giá 8-12 giờ trong hạn mức mới khoảng 30
giờ. Không cộng hạn mức khuyến mãi Colab Pro vì không có gói trả phí.

### Google Colab miễn phí

Chưa dùng Colab trong hai bài, mức dùng đo được bằng 0. Google không
công bố hạn mức GPU cố định: giới hạn động, không bảo đảm, notebook
miễn phí chạy tối đa 12 giờ tùy khả dụng và mẫu sử dụng
(https://research.google.com/colaboratory/faq.html). Không quy đổi
thành số giờ còn lại; chỉ tính là dự phòng phiên ngắn, không đặt phiên
SFT chính lên Colab.

### Weights & Biases

Trang giá W&B ghi gói Free 5 ghế mô hình, lưu trữ 5 GB/tháng, Weave
1 GB/tháng; giấy phép học thuật miễn phí có lưu trữ 200 GB
(https://wandb.ai/site/privately-hosted-pricing/). Chưa kiểm chứng
được gói và mức lưu trữ hiện tại của tài khoản trên trang quản trị.
Run hai bài chỉ ghi chỉ số, cấu hình và panel, không đẩy adapter lên
W&B, nên theo dõi thực nghiệm không phải nút thắt; giữ nguyên cách ghi
này, không bật Weave tracing và không tải checkpoint lên W&B để tránh
phát sinh phí vượt hạn mức. Chi phí giữ 0 đồng, không Modal.
