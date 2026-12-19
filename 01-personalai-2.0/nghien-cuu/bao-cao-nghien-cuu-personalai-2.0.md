# Báo cáo nghiên cứu PersonalAI 2.0

Trạng thái 19/12/2026: báo cáo nghiên cứu trước khi chạy, số thật ở `01-personalai-2.0/bao-cao-bai-1-personalai-2.0.md`.

Ngày lập: 18/12/2026. Phạm vi: Bài 1 trong lộ trình khóa luận, làm xong mới chuyển
sang TKG-Thinker. Báo cáo này gồm nghiên cứu bài báo và mã nguồn, đánh giá khả thi
P0-P3 trên công nghệ miễn phí, kết quả chạy thử nhẹ thật trong VM, trạng thái thật
của lượt Kaggle P1 và bản sửa notebook. Số của bài báo luôn ghi kèm bảng/mục nguồn;
số của nhóm ghi rõ là số của nhóm. Chưa có số Memorize/QA thật của PersonalAI.

## 1. Kết luận ngắn

1. PersonalAI 2.0 là GraphRAG có lập kế hoạch tìm kiếm và sửa kế hoạch trong lúc
   tìm, LLM đóng băng ở inference, không huấn luyện. Đóng góp thật nằm ở vòng lặp
   kế hoạch - clue-query - duyệt đồ thị - tổng hợp, không nằm ở thuật toán duyệt
   (dùng lại của PersonalAI 1.0).
2. Điểm mạnh rõ nhất là câu multi-hop: 2WikiMultihopQA và MuSiQue hơn HippoRAG 2,
   tắt plan enhancement giảm trung bình 18 điểm phần trăm (Bảng VI). Điểm yếu:
   single-hop thua hoặc hòa, chi phí rất cao (136 giây/câu, 42 LLM call/câu,
   Bảng XXIII/XXVIII), precision truy xuất giảm một nửa để lấy recall (Bảng VIII).
3. Tái hiện đầy đủ không khả thi miễn phí: riêng xây 5 đồ thị tốn 235 giờ trên máy
   tác giả (Bảng XII). Quy mô đúng cho nhóm là P1 khói thử 20 tài liệu/20 câu, P2
   100 câu HotpotQA, P3 ablation 3 cấu hình, ghi rõ phạm vi đồ thị và độ lệch.
4. Lượt Kaggle P1 chưa từng chạy tới Memorize: Version 1 và 2 đều FAILED ở Cell 7
   thiếu `langchain_community`. Đã sửa notebook và gắn tracking; cần một lượt chạy
   thật mới có số và biểu đồ tracking thật.
5. Mã nguồn HEAD hiện tại (v2.4.2, 22/11/2026) đã khác commit notebook đang ghim
   (82bf3ac) ở sửa lỗi trùng node-id và tổ chức environment, đồng thời mặc định
   chuyển sang stack nhúng Kuzu + Chroma + BM25 in-memory chỉ cần Ollama. Đây là
   phương án chạy được thật trên Kaggle, nhưng lệch vendor so với thí nghiệm gốc
   và phải ghi rõ, không gọi là tái hiện nguyên trạng.

## 2. Bài báo

Nguồn: arXiv:2605.13481, bản mới nhất v5 sửa cuối 06/11/2026, preprint chưa qua
phản biện. 11 tác giả, liên hệ Mikhail Menschikov. Bài tiền thân PersonalAI 1.0 đã
đăng IEEE Access 2026. Cảnh báo trích dẫn: header HTML v5 in sai DOI của bài 1.0;
tóm tắt v1 có số khác v5, chỉ dùng số v5; footnote Mục IV-C link sai tên repo
(có gạch nối), release thí nghiệm là v2.3.7 của `Dzigen/PersonalAI`.

### 2.1. Kiến trúc

Memorize pipeline không trình bày trong bài này, dùng lại của bài 1.0. Đồ thị bộ
nhớ gồm 3 loại đỉnh object, thesis, episodic, cạnh thường và hyperedge, thuộc
tính văn bản và embedding đánh chỉ mục riêng (Mục IV-C). Xây đồ thị bằng LLM trích
triple, chống trùng bằng exact string match nên cùng kiến thức diễn đạt khác nhau
tạo subgraph rời nhau (Mục VI-C, VIII). Ngữ nghĩa hình thức từng loại đỉnh không
định nghĩa trong v5; muốn trích chính xác phải đọc bài 1.0.

QA pipeline (Mục III, Phụ lục A):

0. Tiền xử lý câu hỏi: khử nhiễu, tăng cường, phân rã thành câu con, tốn 7 LLM
   call (Bảng XXIV). Kết quả ablation cho thấy tắt hết là tốt nhất cho HotpotQA.
1. LLM sinh kế hoạch tìm kiếm ban đầu, tối đa 8 bước.
2. Trích entity từng bước, khớp tối đa Vm đỉnh object bằng dense embedding + BM25.
   Giá trị Vm không có trong bài.
3. Sinh tối đa Cm clue-query, mỗi clue-query viết lại bước theo một nhóm đỉnh.
   Cm khảo sát 1-8 (Bảng V), cấu hình chính nhiều khả năng Cm = 8.
4. Mỗi clue-query dẫn một lượt KGraphTraverse độc lập bằng BeamSearch,
   WaterCircles, NaiveRetriever dùng lại của bài 1.0; tổ hợp BS+NR và BS+WC.
   Planning chỉ quyết định clue-query và đỉnh bắt đầu. Lọc triple loại episodic,
   giữ top Fm; Fm không có trong bài.
5. Tổng hợp 2 tầng: clue-answer từng clue-query, rồi kiến thức của bước.
6. LLM phán đoán đủ kiến thức chưa; chưa đủ thì SearchPlanEnhance viết lại các
   bước chưa làm dựa trên kiến thức vừa tìm. Hết 8 bước thì trả "No Answer".
7. Gộp đáp án các câu con.

Siêu tham số duyệt (Phụ lục D): BeamSearch max_depth 3, max_paths 18,
mean_alpha 0,75, threshold 0,5, fetch_n 50; WaterCircles hyper_num 15,
episodic_num 15, chain_triplets_num 25, other_triplets_num 6; NaiveRetriever
max_k 50. Backbone Qwen2.5 7B qua Ollama, embedder multilingual-e5-large + BM25,
temperature 0, seed 42, cache bật, máy TITAN RTX 24GB, RAM 504GB (Mục IV-C).

### 2.2. Dữ liệu, metric, kết quả chính

Subset đã chuẩn bị (Bảng II): NQ 2.000 câu/3.970 tài liệu, TriviaQA 500/4.925,
HotpotQA 2.000/3.933, 2Wiki 2.000/4.596, MuSiQue 1.931/4.185; lấy các cặp đầu
tiên, lọc tài liệu 64-1.024 ký tự (Phụ lục C). Bảng IX cho thấy HotpotQA toàn bộ
tài liệu supporting, nhiều khả năng đồ thị chỉ chứa đoạn vàng, không có đoạn gây
nhiễu của setting distractor. Đây là suy luận cần kiểm chứng trên dữ liệu, và là
lý do điểm HotpotQA của bài báo không so trực tiếp với HotpotQA gốc.

RQ1 chấm 1.000 câu/benchmark, RQ2-RQ5 chỉ 100 câu đầu (Mục IV-B). Không trộn hai
quy mô này. Metric chính là LLM-as-a-Judge bằng chính Qwen2.5 7B, cùng model với
generator và model xây đồ thị, chấm nhị phân. Kiểm chứng người trên 1.500 đáp án:
Krippendorff alpha 0,93, agreement 0,95, Pearson 0,88, kappa 0,88 (Phụ lục G);
judge khắt khe hơn người 0,02-0,03. Prompt judge trống trong HTML v5, không trích
được.

Bảng III, điểm judge, cấu hình không tiền xử lý: NQ 0,72, TriviaQA 0,77,
HotpotQA 0,70, 2Wiki 0,61, MuSiQue 0,42, trung bình 0,64. Có tiền xử lý:
0,70/0,75/0,62/0,65/0,39, trung bình 0,62. HippoRAG 2 contriever trung bình 0,63,
dẫn đầu NQ và TriviaQA; LightRAG m-e5-large dẫn đầu NQ 0,83. PersonalAI 2.0 dẫn
đầu 2/5 benchmark. Tuyên bố "+9 điểm" trộn cấu hình tốt nhất từng benchmark; một
cấu hình duy nhất cho trung bình +7 đến +7,5 điểm, và trên 2Wiki chênh lệch mất ý
nghĩa sau hiệu chỉnh Holm (p Holm 0,1617, Bảng XX), MuSiQue vẫn có ý nghĩa.
Bảng VIII: recall truy xuất triple 0,35 so với 0,21 của bài 1.0, precision 0,13
so với 0,26; bài không nêu cỡ mẫu và định nghĩa gold triple nên không tái lập
được bảng này.

### 2.3. Ablation, chi phí, hạn chế

- Số bước tối đa (Bảng IV): trung bình 0,63 ở 2 bước, 0,67 ở 8 bước, trên 8 không
  thêm lợi ích. Multi-hop cần 8, single-hop chỉ cần 2-4.
- Clue-query (Bảng V): 1 lên 8 cho +3 điểm trung bình, xu hướng từng benchmark
  không đơn điệu, mỗi ô 100 câu nên chênh nhỏ nằm trong nhiễu.
- Plan enhancement (Bảng VI): tắt giảm trung bình 18 điểm. HotpotQA BS+NR bật
  0,75, tắt 0,58; BS+WC bật 0,73, tắt 0,59; NR bật 0,75, tắt 0,55. Sụt giảm tập
  trung ở multi-hop, TriviaQA gần như không đổi.
- Tiền xử lý (Bảng VII): tắt cả ba đạt trung bình 0,66 cao nhất, bật cả ba 0,59.
  HotpotQA tốt nhất khi tắt hết 0,73. Cấu hình P2 của nhóm phải tắt tiền xử lý.
- Xây đồ thị (Bảng XII): HotpotQA 3.933 tài liệu tốn 35 giờ, 1,87 tài liệu/phút;
  5 đồ thị 235 giờ. Hai số tốc độ trong bài không khớp nhau (1,63 ở Mục IV-C,
  1,67 trung bình Bảng XII), trích phải ghi nguồn.
- Latency (Bảng XXIII): trung bình 136 giây/câu, HotpotQA 115 giây, so với 24
  giây của bài 1.0. LLM call trung bình 42/câu, HotpotQA 44 (Bảng XXVIII).
  Prompt token trung bình 37.833/câu (Bảng XXIX); Mục VIII ghi số khác do gọi
  tổng token là prompt token, trích chi phí dùng Bảng XXIX.
- Hạn chế tác giả tự nêu (Mục VIII): phụ thuộc LLM backbone; ontology đơn giản,
  đỉnh object thiếu định nghĩa, thời gian chuyển thành văn bản, exact match nhân
  bản triple; planning ít ích ở single-hop, lỗi khớp entity lan truyền, đánh đổi
  recall-precision; chi phí latency/token khó triển khai nơi nhạy thời gian.

## 3. Mã nguồn Dzigen/PersonalAI

HEAD `master` ngày 18/12/2026 là commit 1112432, tag v2.4.2, ngày 22/11/2026.
Commit notebook đang ghim, 82bf3ac, là commit sửa README ngày 12/10/2026. Từ đó
tới HEAD có 20 commit, đáng kể nhất: multiple pai-environments, sửa lỗi nghiêm
trọng trùng node-id giữa các type, sửa update_memory và thuộc tính time, cập
nhật metric judge. Thuật toán duyệt và siêu tham số thí nghiệm v2.3.7 gần như
nguyên vẹn, nhưng đồ thị dựng bằng bản cũ có thể dính lỗi node-id, nên báo cáo
phải ghi commit chạy chính xác.

Kiến trúc code: Memorize gồm Extractor trích triple simple và thesis bằng LLM,
episodic giữ nguyên văn, rồi Updator mặc định chỉ thêm, không xóa tri thức cũ.
QA gồm tiền xử lý, KGReasoner medium lặp tối đa 8 bước kế hoạch, và gộp đáp án.
Lưu ý quan trọng cho P1: notebook hiện tại dùng weak reasoner + BFS, không phải
medium reasoner có plan enhancement, nên P1 chỉ kiểm chứng pipeline đầu-cuối,
chưa kiểm chứng đóng góp chính của bài. P2/P3 phải chuyển sang medium.

BeamSearch mở rộng path theo triplet kề, chấm điểm bằng truy hồi dense, giữ tối
đa max_paths path mỗi tầng. Có một rủi ro chiều điểm cần kiểm chứng bằng log
trước khi tin kết quả: comment code coi raw_score là cosine distance và lấy path
điểm nhỏ nhất, trong khi connector Chroma mặc định trả similarity. WaterCircles
là BFS theo tên entity tìm chain giao nhau, thực tế luôn depth 1. NaiveRetriever
truy hồi thẳng top-k triplet từ vector DB. Mixture hợp nhất hai retriever khử
trùng, không trọng số. Bộ lọc triple mặc định chỉ giữ simple và hyper.

Siêu tham số thí nghiệm v2.3.7 so với mặc định code: max_paths 18 so với 10,
filter max_k 50 so với 25, clue-query tối đa 8 so với 4, matcher max_n 2 trọng
số dense/BM25 0,2/0,8, tiền xử lý tắt hết, kiểm tra dừng sớm tắt. Chạy P2/P3 phải
chốt theo cột thí nghiệm, không để mặc định code lặng lẽ thay đổi bài toán.
Ký hiệu Vm/Fm không có trong code; ánh xạ Vm là max_paths, Fm là filter max_k chỉ
là suy luận.

Stack: compose gốc 15 service, RAM reservations 100GB, limits 184GB, image cá
nhân, Neo4j Enterprise, đường dẫn máy tác giả, giả định 2 GPU. DVC trỏ SSH nội bộ
không kéo được dữ liệu. Nhưng mặc định code HEAD dùng Kuzu nhúng, Chroma nhúng,
BM25 và KV in-memory, chỉ bắt buộc Ollama. Thế hệ cấu hình thí nghiệm cũ dùng
Neo4j, Milvus/Qdrant, OpenSearch, Mongo, Redis, Ollama, tức 6 service lõi mà
notebook P1 đang dựng tay từng binary trên Kaggle.

## 4. Khả thi P0-P3 trên công nghệ miễn phí

VM hiện tại 7,8GB RAM, không Docker, không Ollama, không GPU: không chạy được cả
stack gốc lẫn stack tối thiểu 6 service. Máy cá nhân cần Docker và khoảng 16GB
RAM cho stack tối thiểu, cấu hình máy của Triệu chưa rõ. Colab miễn phí 1 GPU T4,
RAM khoảng 12,7GB, đã hết quota sau các lần chạy 26-27/11 và kẹt đăng nhập trường.
Kaggle T4 x2, RAM 31Gi đã kiểm chứng thật, chạy server-side đóng tab vẫn chạy,
là nền tảng khả thi nhất hiện tại. Điểm kẹt không còn là RAM mà là import chain
mong manh, thời gian phiên và quota GPU tuần.

Ước tính thời gian suy tuyến tính từ số bài báo, chưa đo trên Kaggle: P1 xây 20
tài liệu khoảng 11-40 phút tùy tốc độ thật, QA 20 câu khoảng 38 phút ở 115
giây/câu, cộng setup 45-70 phút, tổng 2,5-4 giờ như notebook ước tính. P2 xây
200 tài liệu vàng khoảng 1,8 giờ, QA 100 câu khoảng 3,2 giờ một cấu hình; P3
thêm hai cấu hình khoảng 6,4 giờ QA nữa nếu dùng chung đồ thị. Tổng P2+P3 vượt
một phiên Kaggle nếu tính cả setup và lỗi, cần checkpoint theo câu và chia phiên.
Nạp toàn bộ 3.933 tài liệu như bài báo tốn khoảng 35 giờ xây, không khả thi;
nạp chỉ 200 tài liệu vàng thì đồ thị dễ hơn bài báo và điểm cao giả tạo. Phương
án trung thực: nạp 200 tài liệu vàng cộng tài liệu gây nhiễu từ pool 3.933 theo
tỉ lệ ghi rõ, hoặc giữ pool 200 và ghi nhãn rõ phạm vi đồ thị thu nhỏ, không so
trực tiếp 0,75 của Bảng VI.

Hai phương án chạy thật:

- Phương án A, tiếp tục notebook 6 service ghim 82bf3ac đã sửa lỗi import. Ưu
  điểm: gần vendor thí nghiệm cũ, đã đầu tư nhiều vá. Nhược: stack nặng, còn
  nhiều lỗi khởi tạo tiềm ẩn, đồ thị có thể dính lỗi node-id của bản cũ, QA đang
  là weak reasoner.
- Phương án B, stack nhúng HEAD v2.4.2: Kuzu, Chroma, BM25/KV in-memory, Ollama
  qwen2.5:7b, medium reasoner, siêu tham số thí nghiệm. Ưu điểm: nhẹ, ít service,
  có sửa lỗi node-id, đúng đóng góp planning. Nhược: lệch vendor, embedder mặc
  định e5-base thay vì m-e5-large, phải ghi rõ độ lệch và không gọi tái hiện
  nguyên trạng. Cần kiểm chứng chiều điểm BeamSearch với Chroma bằng log nhỏ.

Khuyến nghị: chạy P1 bằng phương án A đã sửa một lượt để lấy số đầu-cuối và đóng
vòng lỗi Kaggle; song song chuẩn bị phương án B cho P2/P3. Nếu P1 lại chết ở
import/khởi tạo, chuyển hẳn sang B thay vì vá tiếp stack 6 service.

## 5. Trạng thái Kaggle P1 và bản sửa

Notebook private, GPU T4 x2. Version 2 ngày 30/11/2026 FAILED sau 8 phút 56 giây,
Version 1 Failed sau 8 phút 34 giây. Cell 1-6 chạy, Cell 7 lỗi thiếu
`langchain_community`, các cell Memorize/QA/summary/đóng gói chưa từng chạy,
output 0 file, chưa có số Memorize, latency, EM. RAM sau Cell 3 dùng 3,7/31 Gi.

Nguyên nhân: `InMemoryVectorConnector.py` import FAISS từ `langchain_community`,
code import eager mọi connector. Đã sửa: thêm `langchain-community==0.3.31` đúng
ghim requirements của repo, `langchain-core==0.3.78` theo metadata tương thích,
`faiss-cpu==1.12.0`, `wandb`, kiểm tra import ở Cell 7, đổi marker pip. Bản dùng
cho lượt tiếp theo là `../kaggle-personalai-p1-tracking.ipynb`, đã gắn tracking
log Memorize docs/phút, latency/EM từng câu, RAM/VRAM theo bước. Chi tiết ở
`ghi-chu-loi-kaggle-p1.md`. Đây là sửa kiểm chứng tĩnh, chưa chạy lại.

## 6. Chạy thử nhẹ thật trong VM

Để có số thật về độ khó truy hồi 2-hop trước khi dựng stack, nhóm chạy chẩn đoán
TF-IDF thuần thư viện chuẩn trên HotpotQA đã chuẩn bị, script
`chay-thu-nhe-truy-hoi.py`, kết quả `ket-qua-chay-thu-nhe.json`, trace
`trace-chay-thu-nhe.json`, log `log-chay-thu-nhe.txt`. Đây không phải tái hiện
PersonalAI: không đồ thị tri thức, không LLM, không lập kế hoạch, TF-IDF thay
dense+BM25. Phương pháp: truy hồi đơn lượt top-k so với 2 bước mở rộng truy vấn
bằng tiêu đề context bước 1. Metric: recall và tỉ lệ đủ cả hai context vàng.

| Quy mô | Phương pháp | recall@2 | đủ 2 vàng@2 | recall@5 | đủ 2 vàng@5 |
|---|---|---:|---:|---:|---:|
| P1: 20 câu, pool 40 | đơn lượt | 0,975 | 0,95 | 0,975 | 0,95 |
| P1: 20 câu, pool 40 | 2 bước | 0,975 | 0,95 | 0,975 | 0,95 |
| P2: 100 câu, pool 200 | đơn lượt | 0,915 | 0,83 | 0,975 | 0,95 |
| P2: 100 câu, pool 200 | 2 bước | 0,915 | 0,83 | 0,965 | 0,93 |
| P2: 100 câu, pool 3.933 | đơn lượt | 0,825 | 0,66 | 0,900 | 0,80 |
| P2: 100 câu, pool 3.933 | 2 bước | 0,760 | 0,52 | 0,875 | 0,75 |

Toàn bộ chạy 0,67 giây, RAM đỉnh 45,8 MB. Đáp án nguyên văn nằm trong top-2 ở
75,0% câu không phải yes/no trên pool đầy đủ, top-5 là 82,95%.

Phân tích lỗi: trên pool 3.933, đơn lượt không đủ hai context vàng ở top-2 trong
34/100 câu. Mở rộng truy vấn ngây thơ bằng tiêu đề cứu được 6 câu nhưng làm hỏng
20 câu đang đúng, nên thua đơn lượt. Ví dụ hỏng: câu về đạo diễn Scott Derrickson
và Ed Wood, mở rộng bằng tiêu đề Ed Wood kéo theo Norwegian Wood và Ed Martin,
đẩy Scott Derrickson xuống hạng 3. Ví dụ cứu được: câu Animorphs, mở rộng giúp
The Hork-Bajir Chronicles lên top-2. Bài học dùng được: mở rộng truy vấn không
kiểm soát gây trôi chủ đề; giá trị của plan enhancement trong bài báo nằm ở chỗ
LLM viết lại bước tìm kiếm theo kiến thức trung gian và phán đoán dừng, không
phải cứ thêm từ khóa. Đây là giả thuyết giải thích, không phải kết quả ablation
của PersonalAI.

Pool 40/200 chỉ chứa context vàng nên số cao giả tạo, đúng cảnh báo phạm vi đồ
thị ở Mục 4. Pool 3.933 mới là mốc chẩn đoán trung thực cho P2.

## 7. Biểu đồ và tracking

Quy tắc: biểu đồ phải sinh thật trong quá trình chạy qua web theo dõi thí nghiệm,
log metric theo từng bước; không vẽ lại từ số liệu sau chạy, không tracking giả.
Đã chuẩn bị `tracking/run_tracker.py`, bản notebook P1 gắn tracking, hướng dẫn
`tracking/README-tracking.md`. Metric log trong lúc chạy: Memorize docs_done và
docs_per_min mỗi 30 giây, QA latency/EM/contains từng câu, RAM/VRAM, summary cuối
run. P2/P3 dùng tên run riêng cho 3 cấu hình để web theo dõi tự dựng biểu đồ cột
so sánh, đường latency theo câu; khoảng tin cậy tính từ điểm từng câu của lần
chạy thật, ghi cỡ mẫu khi trích.

Chưa có lần chạy thật hoàn chỉnh nên chưa có biểu đồ tracking thật nào. Báo cáo
này không kèm biểu đồ vẽ lại. Khi trích vào báo cáo gửi thầy phải phân biệt:
biểu đồ tracking của lần chạy thật kèm tên run/ngày/cấu hình/cỡ mẫu, biểu đồ trích
từ bài báo kèm số bảng, sơ đồ minh họa tự vẽ ghi nhãn minh họa.

## 8. Lộ trình tiếp theo và quyết định cần Triệu chốt

1. Chạy notebook P1 tracking trên Kaggle, đặt `WANDB_API_KEY` trong Kaggle Secrets
   trước Save & Run All. Nghiệm thu: 20 tài liệu nạp xong, 20 câu có trace,
   summary có docs/phút, latency, EM, link run tracking.
2. Nếu P1 qua: chuyển QA sang medium reasoner, chốt siêu tham số thí nghiệm,
   quyết định phạm vi đồ thị P2 và phương án A hay B.
3. P2: 100 câu HotpotQA đầu, BS+NR, plan enhancement bật, tắt tiền xử lý, chấm
   judge Qwen2.5 7B kèm chấm tay mẫu con đối chiếu.
4. P3: cùng đồ thị và 100 câu, tắt plan enhancement và BS+WC, báo cáo số câu đổi
   trạng thái đúng/sai kiểu McNemar kèm khoảng tin cậy, không chỉ chênh điểm.
5. Phân tích 10 câu sai theo nhóm: không tìm thấy bằng chứng, kế hoạch sai, tổng
   hợp sai; giữ trace đúng và trace sai.
6. Viết báo cáo bài 1 gửi thầy sau khi Triệu duyệt. Chưa xong các bước trên thì
   chưa mở TKG-Thinker.

Quyết định cần Triệu: có đặt khóa Weights & Biases để có biểu đồ web thật không;
chọn phương án A tiếp tục stack 6 service hay B stack nhúng HEAD cho P2/P3; phạm
vi đồ thị P2 là pool 200 tài liệu vàng hay thêm gây nhiễu từ pool 3.933.

## 9. Đầu ra kèm báo cáo

- `chay-thu-nhe-truy-hoi.py`, `ket-qua-chay-thu-nhe.json`,
  `trace-chay-thu-nhe.json`, `log-chay-thu-nhe.txt`: chạy thử nhẹ thật.
- `ghi-chu-loi-kaggle-p1.md`: lỗi Kaggle Version 1/2 và cách sửa.
- `tracking/run_tracker.py`, `tracking/README-tracking.md`,
  `tracking/kaggle-personalai-p1-tracking.ipynb`: tracking cho lần chạy thật.
- `../kaggle-personalai-p1.ipynb`, `../kaggle-personalai-p1-tracking.ipynb`:
  notebook đã sửa để chạy lượt tiếp theo.
