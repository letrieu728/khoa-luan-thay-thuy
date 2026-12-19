# Báo cáo Bài 1 - PersonalAI 2.0

Ngày lập: 19/12/2026. Trạng thái: hoàn thành P1, P2, P3a, P3b. Chưa gửi thầy.

## 1. Mục tiêu

- Dựng và chạy pipeline PersonalAI 2.0 trên nền tảng miễn phí, chi phí 0 đồng.
- Đo tốc độ dựng đồ thị bộ nhớ, độ trễ hỏi đáp và chất lượng trả lời trên HotpotQA.
- Kiểm chứng đóng góp của plan enhancement và thuật toán duyệt BS+NR so với BS+WC
  bằng ablation một biến.
- Ghi rõ mọi độ lệch so với bài báo, không trộn số của nhóm với số của bài báo.

Bài báo: PersonalAI 2.0, arXiv:2605.13481 v5, preprint chưa qua phản biện.
Mã nguồn gốc: `Dzigen/PersonalAI`, commit chạy `82bf3ac`.

## 2. Phương pháp

Quy trình bốn bước:

| Bước | Nội dung | Quy mô |
| --- | --- | --- |
| P1 | Khói thử đường ống đầu-cuối, weak reasoner + BFS | 20 tài liệu, 20 câu |
| P2 | Cấu hình mốc BS+NR, plan enhancement bật, medium reasoner | 200 tài liệu vàng, 100 câu |
| P3a | Ablation: tắt plan enhancement, giữ BS+NR | 200 tài liệu vàng, 100 câu |
| P3b | Ablation: đổi retriever thứ hai NR sang WC, plan bật | 200 tài liệu vàng, 100 câu |

Mỗi lượt P2/P3a/P3b dựng lại đồ thị từ đầu, checkpoint từng câu, log metric
theo thời gian thật lên Weights & Biases. Biểu đồ trong báo cáo là ảnh panel
xuất trực tiếp từ W&B, không vẽ lại từ số tổng hợp.

Chấm điểm ba thang:

- EM: đáp án khớp nguyên văn đáp án vàng sau chuẩn hóa. Thang tự định nghĩa.
- contains_gold: đáp án chứa đáp án vàng. Thang tự định nghĩa.
- LLM Judge cục bộ: Qwen2.5 7B qua Ollama chấm CORRECT/WRONG. Judge hiệu chỉnh
  tính `None` và `<|NotEnoughtInfo|>` là sai, vì judge thô chấm CORRECT cho
  đáp án rỗng ở P2 9/12 câu `None`, P3a 4/9, P3b 4/11.

## 3. Cấu hình

- Nền tảng: Kaggle Private, GPU Tesla T4 x2, Internet bật.
- Stack 6 service dựng tay: Neo4j, Qdrant, OpenSearch, MongoDB, Redis, Ollama.
- Mô hình: Qwen2.5 7B (`qwen2.5:7b`), embedding `multilingual-e5-large`.
- Siêu tham số theo thí nghiệm của bài báo: max_paths 18, filter max_k 50,
  clue-query tối đa 8, tiền xử lý tắt, medium reasoner ở P2/P3.
- Dữ liệu: 100 câu HotpotQA đầu tiên, pool 200 tài liệu vàng của chính các câu đó.
- Tracking: W&B project `personalai-2.0`, run `6wtx9pzh` (P1), `36zg8fis` (P2),
  `iw4fu26t` (P3a), `ic0239ke` (P3b).

## 4. Độ lệch so với bài báo

| Hạng mục | Bài báo | Lượt chạy của nhóm |
| --- | --- | --- |
| Đồ thị HotpotQA | 3.933 tài liệu, dựng 35 giờ (Bảng XII) | 200 tài liệu vàng, không tài liệu gây nhiễu |
| Cỡ mẫu chấm | 1.000 câu (Bảng III), 100 câu ablation (Bảng VI) | 100 câu |
| Judge | Qwen2.5 7B của tác giả, kiểm chứng người alpha 0,93 | Qwen2.5 7B cục bộ tự chấm, chưa kiểm chứng người |
| Phần cứng | TITAN RTX 24GB, RAM 504GB | Kaggle T4 x2, RAM 31,35 GB |
| Stack | Compose gốc của repo | Stack 6 service dựng tay, Neo4j Community |
| Độ trễ mốc | HotpotQA 115 giây/câu (Bảng XXIII) | Đo ở quy mô thu nhỏ, không so trực tiếp |

Kết luận chất lượng dùng judge hiệu chỉnh kèm contains_gold. EM thấp do đáp án
dạng câu dài, không dùng làm thang chính.

## 5. Kết quả P1

Lượt Version 8: EM 0/20, hệ rơi về in-memory fallback do thiếu driver Neo4j,
số chất lượng không dùng được. Sửa driver `neo4j==6.4.1`, chạy lại Version 9:

- Memorize: 20/20 tài liệu, 8,62 phút, 2,319 tài liệu/phút.
- QA: 20/20 câu, 0 lỗi chạy, EM 2/20, contains_gold 8/20.
- Độ trễ: trung bình 16,1 giây/câu, tối đa 31,1 giây.
- Cấu hình weak + BFS chỉ kiểm chứng đường ống, không kiểm chứng đóng góp
  chính của bài báo.

Chi tiết: `ket-qua-p1-kaggle-2026-12-18.md`.

## 6. Kết quả P2/P3 và bảng 3 cấu hình

| Chỉ số | P2 BS+NR plan bật | P3a BS+NR plan tắt | P3b BS+WC plan bật |
| --- | --- | --- | --- |
| Memorize | 200/200, 68,79 phút, 2,907/min | 200/200, 86,89 phút, 2,302/min | 200/200, 70,42 phút, 2,840/min |
| EM | 3/100 | 3/100 | 2/100 |
| contains_gold | 53/100 | 48/100 | 49/100 |
| Judge thô | 61/100 | 57/100 | 59/100 |
| Judge hiệu chỉnh | 52/100 | 53/100 | 55/100 |
| Độ trễ trung bình | 34,9 s/câu | 42,5 s/câu | 36,0 s/câu |
| Độ trễ trung vị / tối đa | 32,8 / 138,9 s | 37,0 / 132,9 s | 33,7 / 117,3 s |
| `None` | 12 | 9 | 11 |
| `<|NotEnoughtInfo|>` | 12 | 16 | 16 |
| Sai nội dung | 24 | 22 | 18 |

Khoảng tin cậy Wilson 95% ở n=100: judge hiệu chỉnh P2 0,423-0,615,
P3a 0,433-0,625, P3b 0,452-0,644. Chồng lấp rộng, không kết luận cấu hình
nào hơn chắc chắn. Paired win/loss judge hiệu chỉnh: P2 vs P3a 11-12,
P2 vs P3b 10-13, P3a vs P3b 10-12, hòa 77-78/100.

Đối chiếu bài báo Bảng VI, HotpotQA 100 câu: BS+NR plan bật 0,75, plan tắt
0,58, BS+WC plan bật 0,73. Số của nhóm thấp hơn ở cả ba cấu hình và thứ tự
khác bài báo, trong điều kiện đồ thị nhỏ hơn, judge tự chấm và stack dựng tay.

Nhận định kĩ thuật:

- Tắt plan enhancement: judge hiệu chỉnh 52 lên 53, contains_gold 53 xuống 48,
  độ trễ trung bình tăng 7,6 s/câu, `<|NotEnoughtInfo|>` tăng 12 lên 16.
  Không đo được đóng góp dương của plan enhancement trên tập con này, trái
  chiều với mức giảm 17 điểm khi tắt plan trong bài báo.
- Đổi NR sang WC: judge hiệu chỉnh 52 lên 55, contains_gold 53 xuống 49,
  sai nội dung giảm 24 xuống 18, nhóm không trả lời tăng 24 lên 27.
- Giới hạn lớn nhất: 24-27/100 câu không sinh đáp án nội dung ở mọi cấu hình.

Chi tiết: `ket-qua-p2-kaggle-2026-12-18.md`,
`ket-qua-p3a-kaggle-2026-12-19.md`, `ket-qua-p3b-kaggle-2026-12-19.md`,
`so-sanh-p2-p3a-p3b-2026-12-19.md`.

## 7. Biểu đồ

Ảnh panel W&B trong `hinh-anh/`, xuất trực tiếp từ run thật:

- So sánh 3 cấu hình: `So-sanh_summary_bar.png`,
  `So-sanh_qa_judge_acc.png`, `So-sanh_qa_em_cum.png`,
  `So-sanh_qa_contains_gold.png`, `So-sanh_qa_latency_mean_cum.png`,
  `So-sanh_qa_latency_s.png`, `So-sanh_memorize_docs_per_min.png`.
- Từng lượt: tiền tố `P2_`, `P3a_`, `P3b_` gồm Memorize tiến độ và tốc độ,
  EM tích lũy, judge tích lũy, độ trễ, bộ nhớ GPU.
- Report so sánh riêng tư trên W&B, bản nháp chưa publish:
  https://forge.coreweave.com/wandb/24022750-vietnamnet/personalai-2.0/reports/Untitled-Report--VmlldzoxODQ1OTI1Nw/edit?draftId=VmlldzoxODQ1OTI1Nw==

![Cột so sánh 3 cấu hình](hinh-anh/So-sanh_summary_bar.png)

![Judge tích lũy 3 cấu hình](hinh-anh/So-sanh_qa_judge_acc.png)

![Độ trễ trung bình tích lũy 3 cấu hình](hinh-anh/So-sanh_qa_latency_mean_cum.png)

Chưa có trên W&B: heatmap câu hỏi x cấu hình, scatter độ trễ x chất lượng,
paired win/loss dạng biểu đồ, cột kèm khoảng tin cậy. Số paired và khoảng
tin cậy trình bày dạng bảng ở mục 6, tính từ dữ liệu từng câu thật.

## 8. Phân tích lỗi

Dữ liệu từng câu đủ cả ba lượt: `qa_results.jsonl` và `judge_results.jsonl`
của P2, P3a, P3b, mỗi lượt 100 câu. Phân nhóm theo judge hiệu chỉnh:

| Nhóm lỗi | P2 | P3a | P3b |
| --- | --- | --- | --- |
| `None` - tổng hợp cuối không sinh đáp án | 12 | 9 | 11 |
| `<|NotEnoughtInfo|>` - hệ kết luận thiếu thông tin | 12 | 16 | 16 |
| Sai nội dung - có đáp án, judge chấm sai | 24 | 22 | 18 |
| Tổng sai | 48 | 47 | 45 |

30/100 câu sai ở cả ba cấu hình, 36/100 đúng ở cả ba. Lỗi tập trung ở câu
khó chung, không tập trung ở một cấu hình.

Mười câu sai tiêu biểu, đọc trực tiếp từ dữ liệu từng câu:

| qa_idx | Đáp án vàng | P2 / P3a / P3b | Nhóm lỗi |
| --- | --- | --- | --- |
| 17 | yes | `None` / `None` / `None` | Không sinh đáp án, câu yes/no về hai nhà soạn nhạc opera |
| 24 | World's Best Goalkeeper | `None` / `None` / `None` | Không sinh đáp án, câu cầu nối hai bước |
| 48 | yes | `None` / `None` / `None` | Không sinh đáp án, câu yes/no về hai loại cây |
| 15 | 9,984 | NotEnoughtInfo cả ba | Thiếu thông tin, câu số dân cư hai bước |
| 58 | 35,124 | NotEnoughtInfo cả ba | Thiếu thông tin, câu số dân cư theo điều tra 2001 |
| 11 | David Weissman | `None` / NotEnoughtInfo / `None` | Không sinh đáp án, câu biên kịch hai bước |
| 1 | Chief of Protocol | Sai nội dung / NotEnoughtInfo / Sai nội dung | Tổng hợp chọn sai chức vụ của Shirley Temple |
| 77 | Apalachees | Seminole / Seminole / Ais | Truy hồi hoặc tổng hợp chọn sai thực thể |
| 93 | no | Yes cả hai chứa gin / tương tự / tương tự | Suy luận yes/no sai ở cả ba cấu hình |
| 7 | 3,677 seated | Đáp án chứa đúng 3,677 ở cả ba, judge chấm sai | Lỗi thang chấm, không phải lỗi hệ |

Câu 7 và câu 87 cho thấy judge cục bộ có âm tính giả: đáp án chứa đáp án
vàng nhưng judge chấm WRONG. Cộng lỗi dương tính giả trên đáp án rỗng ở
mục 2, judge cục bộ chỉ dùng kèm contains_gold và judge hiệu chỉnh.

Trace đúng tiêu biểu, qa_idx 0: câu hỏi hai nhà làm phim cùng quốc tịch,
đáp án vàng `yes`, cả ba cấu hình trả đúng dạng câu đầy đủ, judge CORRECT,
contains_gold đạt, EM trượt do đáp án dài. Trace sai tiêu biểu: qa_idx 17,
cả ba cấu hình trả `None` cho câu yes/no đơn giản.

Lỗi kĩ thuật còn tồn tại: `AttributeError: 'Neo4jGraphConnector' object has
no attribute 'execute_query'` ở nhánh kiểm tra sau Memorize, không làm hỏng
lượt chạy, chưa rõ ảnh hưởng ngoài cell kiểm tra.

## 9. Giới hạn

- Pool 200 tài liệu vàng không tài liệu gây nhiễu: bài toán dễ hơn đồ thị
  3.933 tài liệu của bài báo, số chất lượng vẫn thấp hơn bài báo.
- n=100, khoảng tin cậy rộng, chênh lệch 1-5 điểm giữa cấu hình nằm trong nhiễu.
- Judge tự chấm cùng mô hình sinh đáp án, có cả dương tính giả và âm tính giả.
- Mỗi lượt dựng lại đồ thị, tốc độ Memorize dao động 2,302-2,907 tài liệu/phút
  giữa các lượt cùng 200 tài liệu, độ trễ QA chịu ảnh hưởng dao động hạ tầng.
- Chưa đo số lượt gọi LLM mỗi câu và token, chưa đối chiếu chi phí với
  Bảng XXVIII/XXIX của bài báo.
- Chưa kiểm chứng nhánh `execute_query` và chiều điểm BeamSearch với Chroma.

## 10. Kết luận qua cổng Bài 1

Điều kiện qua bài trong README: P1 có số thật, P2 và P3 có bảng kết quả.
Cả ba điều kiện đạt:

- P1 Version 9: Memorize 2,319 tài liệu/phút, EM 2/20, độ trễ 16,1 s/câu.
- P2: bảng 100 câu cấu hình mốc, judge hiệu chỉnh 52/100.
- P3a/P3b: bảng ablation 3 cấu hình kèm khoảng tin cậy và paired win/loss.

Bài 1 hoàn thành ở phạm vi thu nhỏ đã ghi. Bài 2 TKG-Thinker mở khóa,
chờ Triệu chốt phạm vi trước khi chạy.

## 11. Đề xuất chuyển Bài 2

- Giữ nguyên kết quả tầng A TKG-Thinker làm mốc: Hits@1 0,2700 trên 200 câu
  MULTITQ, mô hình nền chưa huấn luyện.
- Quyết định tầng B: SFT LoRA + GRPO thu nhỏ, hoặc đào sâu tầng A thêm
  200 câu CronQuestions và phân tích lỗi theo loại câu hỏi.
- Chốt trần giờ GPU miễn phí cho tầng B trước khi chạy.
- Báo cáo Bài 1 gửi thầy sau khi Triệu duyệt, không tự gửi.
