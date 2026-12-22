# Báo cáo Bài 2 - TKG-Thinker

Ngày lập: 20/12/2026. Trạng thái: hoàn thành tầng A đánh giá mô hình nền và
tầng B thu nhỏ SFT QLoRA + GRPO. Chưa gửi thầy.

Tóm tắt: trên cùng mẫu 200 câu MULTITQ phân tầng seed 42, Hits@1 đi từ
0,270 (54/200) ở mô hình nền chưa huấn luyện, lên 0,470 (94/200) sau SFT
QLoRA đánh giá lại bằng harness đã sửa, lên 0,500 (100/200) sau GRPO thu nhỏ
40 bước. Answered đi từ 128/200 lên 200/200 ở cả hai mốc huấn luyện.
Chênh lệch GRPO so với SFT là +6 câu, khoảng Wilson 95% chồng lấp lớn,
chưa kết luận được ý nghĩa thống kê trên mẫu 200 câu. Toàn bộ số tầng B là
run thu nhỏ, không so trực tiếp với 0,855 của bài báo trên toàn bộ test
MULTITQ. Tổng giờ GPU tầng B khoảng 15,0/20 giờ trần, chi phí 0 đồng,
không Modal.

## 1. Mục tiêu và phạm vi

- Đánh giá mô hình nền Qwen2.5-7B-Instruct chưa huấn luyện trên câu hỏi đồ
  thị tri thức thời gian MULTITQ, dùng retriever e5-base-v2 và giao thức
  think-action-observation của bài báo (tầng A).
- Huấn luyện thu nhỏ đúng hai giai đoạn của bài báo: SFT quỹ đạo, rồi GRPO
  reward theo công thức 5-8, trên nền tảng miễn phí (tầng B).
- Đo đóng góp từng giai đoạn trên cùng một mẫu 200 câu, ghi rõ mọi độ lệch
  cấu hình, không trộn số run thu nhỏ với số bài báo.

Bài báo: TKG-Thinker, EMNLP 2026, ACL Anthology tr. 3512-3533,
DOI 10.18653/2026.emnlp-main.152, arXiv:2602.05818. Mã nguồn gốc
`carryTatum/TKG-Thinker`, HEAD đã kiểm chứng `dde197c`.

## 2. Phương pháp

Ba mốc trên cùng mẫu đánh giá 200 câu test MULTITQ, phân tầng theo loại câu
hỏi (equal 63, before_after 41, first_last 38, after_first 23,
before_last 23, equal_multi 12), seed 42, retriever e5-base-v2 top-15,
tối đa 8 lượt tương tác, sinh greedy khi đánh giá:

| Mốc | Nội dung | Thời điểm |
| --- | --- | --- |
| Tầng A | Mô hình nền 4-bit NF4 chưa huấn luyện, harness tự viết | 26/11/2026 |
| SFT tầng B | QLoRA r=16 trên 1.286 quỹ đạo tự dựng, đánh giá harness sửa | 19-20/12/2026 |
| GRPO tầng B | GRPO tự cài 40 bước từ adapter SFT, đánh giá lại 200 câu | 20/12/2026 |

Quỹ đạo SFT tự dựng từ tập train MULTITQ theo mẫu think, plan, một lượt
`search_time` bằng câu hỏi gốc, observation thật từ retriever (8 tài liệu
đầu trong top-15), think, answer. Lọc giữ quỹ đạo mà bằng chứng truy hồi
chứa đáp án vàng, tương ứng rejection sampling của bài báo. Loss chỉ trên
token mô hình sinh, che prompt và observation, đúng Eq. 1 của bài báo.
Hạn ngạch quỹ đạo tăng tỉ lệ hai loại câu yếu nhất ở tầng A
(after_first, before_last).

GRPO: 160 prompt tập train không trùng 6.000 ứng viên SFT, mỗi bước
4 prompt, nhóm 4 rollout/prompt, tổng 640 rollout, temperature 0,7,
LR 5e-6, advantage chuẩn hoá theo nhóm, một lần cập nhật mỗi bước,
checkpoint mỗi 10 bước. Reward theo công thức 5-8 của bài báo: đáp án đúng
nhận 1, trừ phạt format 0,4 nếu sai format; đáp án sai nhận 0,2 format
cộng 0,1 bằng chứng chứa đáp án, cộng fallback 0,1 khi cả đáp án và format
đều sai. Quy tắc quay lui chốt trước: GRPO kém mốc SFT 0,470 thì giữ
adapter-sft.

Tracking W&B project `tkg-thinker`, log loss, reward, Hits@1/EM/answered
tích lũy, RAM/VRAM trong lúc chạy. Biểu đồ là ảnh panel xuất trực tiếp từ
W&B trong `hinh-anh/`, không vẽ lại từ số tổng hợp.

## 3. Cấu hình và độ lệch so với bài báo

| Hạng mục | Bài báo | Lượt chạy này |
| --- | --- | --- |
| Quỹ đạo SFT | 10.271 MULTITQ + 9.712 CronQuestions, teacher GPT-4o, nhiều lượt search | 1.286 MULTITQ sau lọc (mục tiêu 2.000), tự dựng theo mẫu, một lượt `search_time` |
| SFT | Full fine-tuning, 4 epoch, LR 1e-5, cutoff 8192, BF16, LLaMA-Factory | QLoRA r=16, alpha=32, 2 epoch, LR 1e-4, max_len 4096, FP16 khi huấn luyện, mô hình nền 4-bit NF4 |
| RL | GRPO/PPO qua veRL, 80 bước, batch 256, 5 rollout, dữ liệu 5.001 MULTITQ + 5.230 CronQuestions, phạt KL | GRPO tự cài, 40 bước, 160 prompt, nhóm 4 rollout, không mô hình tham chiếu, không phạt KL |
| Phần cứng | 8x NVIDIA A800 80 GB | Kaggle GPU T4 x2, huấn luyện thực tế trên 1 T4 |
| Đánh giá | Toàn bộ test MULTITQ 54.584 câu, Hits@1 0,855 (Qwen2.5-7B SFT+GRPO, Bảng 1) | Mẫu 200 câu phân tầng seed 42 |
| Retriever | e5-base-v2 top-15, server FAISS | e5-base-v2 top-15; tầng A server FAISS, tầng B e5 tự cài trong notebook, lọc thời gian theo tiền tố ngày |

Giữ đúng bài báo: backbone Qwen2.5-7B-Instruct, retriever e5-base-v2
top-15, ngân sách 8 lượt, hệ số reward công thức 5-8, loss masking Eq. 1.
So sánh cặp tầng B với tầng A không thuần một biến do retriever tự cài và
prompt tầng B không có tiền tố `Question: ` như tầng A, nhất quán giữa
huấn luyện và đánh giá tầng B.

## 4. Kết quả tầng A - mô hình nền

Kaggle GPU T4 x2, harness chạy 402,6 phút, tổng phiên 6 giờ 50 phút
51 giây. Đếm lại độc lập từ `results.jsonl` 200 bản ghi khớp summary.
Trường `backend` trong summary ghi "8-bit" là nhãn cũ, cấu hình thật
4-bit NF4.

- Hits@1 (subset) 0,2700 (54/200), EM-style 0,2200 (44/200).
- Answered 128/200, no_answer 72/200, mean_search 2,385 lượt/câu.
- Theo loại câu hỏi: equal 0,4603 (29/63), before_after 0,3415 (14/41),
  equal_multi 0,3333 (4/12), first_last 0,1579 (6/38),
  before_last 0,0435 (1/23), after_first 0,0000 (0/23).
- Theo loại đáp án: entity 0,3262 (46/141), time 0,1356 (8/59).
- Theo mức thời gian: day 0,2403 (31/129), month 0,2571 (9/35),
  year 0,3889 (14/36).

Điểm yếu rõ nhất là câu hỏi thứ tự thời gian after_first và before_last,
cùng hướng với ablation bỏ SFT của bài báo (Bảng 2: after_first 0,078,
before_last 0,084 khi bỏ SFT). Đây là đánh giá mô hình nền, không phải kết
quả TKG-Thinker. Chi tiết:
`chuan-bi-du-lieu-va-danh-gia/kaggle-tkg-tier-a-README.md`,
`ket-qua-tier-a/khoang-tin-cay-tier-a.md`.

## 5. Kết quả SFT và chẩn đoán harness

Kaggle `letrieuzzzz/tkg-tier-b` Version 2, phiên 5 giờ 52 phút 27 giây,
W&B run `8farxcfi`.

- Quỹ đạo sau lọc 1.286, qua cổng G-B1 tối thiểu 1.200: equal 400,
  first_last 350, before_after 289, equal_multi 106, before_last 73,
  after_first 68. Hai loại yếu nhất vẫn ít quỹ đạo nhất sau lọc vì bằng
  chứng truy hồi khó chứa đáp án vàng.
- SFT QLoRA: trainable 40.370.176 tham số (0,5273%), 321 bước tối ưu,
  315,58 phút, loss bước 1 là 1,81278, bước cuối 0,010862,
  grad_norm cuối 0,073842.
- Đánh giá lượt đầu: Hits@1 0,000, EM 0,000, answered 0/200,
  mean_search 0,0, 16,96 phút. Cổng G-B3 trượt cả hai điều kiện, GRPO
  không chạy ở lượt này, đúng quy trình. Phiên fail sau eval tại assert
  cell GRPO, adapter và kết quả vẫn còn trong Kaggle Output.
  Chi tiết: `ket-qua-tier-b/bao-cao-sft-cong-gb3.md`.

Lượt đầu không lưu đầu ra thô nên chưa phân biệt được mô hình sụp định
dạng hay lỗi harness. Chẩn đoán chạy lại từ chính adapter đó, không huấn
luyện lại, Kaggle `letrieuzzzz/tkg-tier-b-diagnostic` Version 1, phiên
2 giờ 19 phút 55 giây, W&B run `psce8kco`. Harness sửa so với lượt đầu:
`model.eval()` tắt LoRA dropout 0,05 còn bật sau huấn luyện; compute BF16
thay FP16; khói thử batch 1, đánh giá lô 4 thay lô 8 left-padding;
`max_new_tokens` 512 thay 256, dừng ở thẻ đóng search/answer đầu tiên;
parser `ast.literal_eval`, action sai chèn observation sửa lỗi thay vì
dừng câu; lưu đầu ra thô từng lượt.

- Khói thử 20 câu: answered 20/20, cổng định dạng tối thiểu 16/20 đạt,
  Hits@1 8/20 = 0,400, EM 8/20, hành động đầu tiên `search_time` 20/20,
  mean_search 1,0, mean_invalid 0,0, 10,43 phút.
- Đánh giá 200 câu: Hits@1 0,470 (94/200), EM 0,470, answered 200/200,
  mean_search 1,0, mean_invalid 0,0, 121,14 phút. Cổng G-B3 đạt cả hai
  điều kiện (Hits@1 tối thiểu 0,35, answered tối thiểu 150/200).

Sửa nhiều biến cùng lúc nên không tách được đóng góp riêng của từng biến.
Kết luận được phép rút ra: số 0/200 nằm ở harness sinh/parse của lượt đầu,
không phải mô hình mất khả năng trả lời sau SFT. Số 0/200 giữ nguyên trong
lịch sử chạy, số 0,470 ghi nhãn "SFT đánh giá lại harness sửa". Chi tiết:
`ket-qua-tier-b/bao-cao-chan-doan-sft.md`.

## 6. Kết quả GRPO

Kaggle `letrieuzzzz/tkg-tier-b-grpo` Version 1, phiên thành công 6 giờ
32 phút 34 giây, W&B run `6859ka4b`. Train GRPO 301,96 phút, checkpoint
step 10/20/30/40, đánh giá lại 81,78 phút.

- Reward trung bình 10 bước đầu 0,573125, 10 bước cuối 0,631875.
  Bước cuối (step 39): reward_mean 0,4625, correct_rate 0,3125,
  format_rate 1, answered_rate 1, mean_search 1, loss -0,002744,
  grad_norm 0,133372. Reward dao động mạnh theo bước vì mỗi bước chỉ
  4 prompt x 4 rollout.
- Đánh giá lại 200 câu: Hits@1 0,500 (100/200), EM 0,500,
  answered 200/200, mean_search 1,0, mean_invalid 0,0.
- Hơn mốc SFT 0,030 tuyệt đối (+6 câu), giữ `adapter-grpo` theo quy tắc
  chốt trước, không quay lui.

Chi tiết: `ket-qua-tier-b/bao-cao-grpo.md`,
`ket-qua-tier-b/summary-grpo.json`.

## 7. Bảng ba mốc và khoảng tin cậy

Cùng mẫu 200 câu MULTITQ phân tầng seed 42:

| Chỉ số | Tầng A mô hình nền | SFT harness sửa | GRPO thu nhỏ |
| --- | ---: | ---: | ---: |
| Hits@1 | 0,270 (54/200) | 0,470 (94/200) | 0,500 (100/200) |
| Wilson 95% Hits@1 | [0,2132; 0,3354] | [0,4020; 0,5391] | [0,4314; 0,5686] |
| EM | 0,220 (44/200) | 0,470 (94/200) | 0,500 (100/200) |
| Answered | 128/200 | 200/200 | 200/200 |
| Mean_search | 2,385 | 1,0 | 1,0 |
| Mean_invalid | chưa ghi | 0,0 | 0,0 |

Đọc số:

- SFT hơn mô hình nền +40 câu, hai khoảng Wilson không chồng lấp.
  So sánh này đồng thời khác adapter SFT, retriever e5 tự cài thay
  server FAISS, lọc thời gian theo tiền tố ngày, prompt không có tiền
  tố `Question: ` và định dạng observation khớp quỹ đạo huấn luyện,
  nên +40 câu là đóng góp của gói huấn luyện và harness đánh giá tầng
  B, chưa tách riêng được phần của adapter SFT. Đóng góp đo được của
  gói nằm ở định dạng hành động, answered
  128 lên 200, đáp án khớp nguyên văn (Hits@1 bằng EM ở cả hai mốc
  huấn luyện, trong khi mô hình nền Hits@1 subset cao hơn EM).
- GRPO hơn SFT +6 câu, hai khoảng chồng lấp lớn. Trên mẫu 200 câu chưa
  kết luận được mức tăng có ý nghĩa thống kê; ghi là tăng điểm, không ghi
  là cải thiện đã chứng minh. Reward tăng từ 0,573 lên 0,632 giữa hai
  nhóm 10 bước là số quá trình trên prompt train, không thay cho kiểm
  định trên tập đánh giá.
- Bài báo Bảng 1: Qwen2.5-7B SFT+GRPO Hits@1 0,855 trên toàn bộ test
  MULTITQ 54.584 câu. Số 0,500 của run thu nhỏ đặt cạnh chỉ để thấy
  khoảng cách quy mô: quỹ đạo ít hơn khoảng 15 lần và hẹp hơn, QLoRA thay
  full fine-tuning, GRPO 160 prompt thay batch 256 x 80 bước, một tập dữ
  liệu thay hai, mẫu 200 câu thay toàn bộ test. Không suy ra tỉ lệ đóng
  góp của từng độ lệch từ một run.

## 8. Biểu đồ

Ảnh panel W&B thật trong `hinh-anh/`:

- SFT: `wandb-sft-loss-8farxcfi.png`, Hits@1/answered phẳng 0 của lượt
  đánh giá harness lỗi hậu tố `8farxcfi`.
- Chẩn đoán SFT harness sửa: `wandb-eval-hits-at-1-cum-psce8kco.png`,
  `wandb-eval-em-cum-psce8kco.png`,
  `wandb-eval-answered-cum-psce8kco.png`, RAM/VRAM hậu tố `psce8kco`.
- GRPO: `wandb-grpo-reward-mean-6859ka4b.png`,
  `wandb-eval-grpo-hits-at-1-cum-6859ka4b.png`,
  `wandb-eval-grpo-answered-cum-6859ka4b.png`, RAM/VRAM hậu tố
  `6859ka4b`. Năm file panel GRPO này có trong bản repo local nhưng
  chưa có trên GitHub, connector đẩy file chỉ nhận UTF-8 nên chưa đẩy
  được PNG; hai hình GRPO tạm bỏ nhúng dưới đây cho tới khi tải năm
  file lên `hinh-anh/` bằng GitHub web hoặc git.

![Loss SFT theo bước](hinh-anh/wandb-sft-loss-8farxcfi.png)

Hình 1. Loss SFT QLoRA 321 bước, panel W&B run `8farxcfi`.

![Hits@1 tích lũy SFT harness sửa](hinh-anh/wandb-eval-hits-at-1-cum-psce8kco.png)

Hình 2. Hits@1 tích lũy đánh giá SFT harness sửa, n=200, panel W&B run
`psce8kco`.

Hình 3 và Hình 4, reward GRPO trung bình theo bước và Hits@1 tích lũy
đánh giá sau GRPO n=200, panel W&B run `6859ka4b`: tạm bỏ nhúng vì file
panel chưa có trên GitHub như ghi ở danh sách trên, tránh hình gãy.

Chưa có biểu đồ Hits@1 theo loại câu hỏi cho ba mốc và nhiệt đồ loại câu
hỏi x mốc: dữ liệu từng câu của SFT/GRPO nằm trong Kaggle Output
(`eval200_raw.jsonl`, `eval200_grpo_raw.jsonl`), chưa đưa vào repo.
Không vẽ lại từ số tổng hợp.

## 9. Giới hạn

- Quỹ đạo hẹp: adapter luôn gọi đúng một lượt `search_time` rồi trả lời,
  mean_search 1,0 ở cả SFT và GRPO, khác hành vi nhiều lượt và 5 công cụ
  thời gian của bài báo. Các hàm `search_specific`, `search_before`,
  `search_after`, `search_between` không xuất hiện ở hành động đầu tiên
  của khói thử. GRPO 40 bước không mở rộng hành vi search. Đây là giới
  hạn trực tiếp của quỹ đạo tự dựng một lượt, và là điểm yếu nhất của run
  thu nhỏ so với phương pháp gốc.
- Mẫu đánh giá 200 câu: khoảng Wilson rộng khoảng 0,14, chênh lệch dưới
  khoảng 0,07 giữa hai mốc cùng mẫu chưa phân biệt được bằng khoảng tin
  cậy đơn giản. Chưa có kiểm định cặp theo từng câu giữa SFT và GRPO vì
  dữ liệu từng câu chưa vào repo.
- Một tập dữ liệu MULTITQ, chưa chạy CronQuestions. Bài báo cho thấy
  ablation không đối xứng giữa hai tập (bỏ temporal retriever giảm
  39,7 điểm MULTITQ, 7,2 điểm CronQuestions), nên số MULTITQ không suy
  sang CronQuestions.
- Quỹ đạo lọc bằng bằng chứng chứa đáp án vàng: mô hình học trả lời khi
  bằng chứng đã chứa đáp án, chưa học tự sửa khi truy hồi sai. Reward
  retrieval của GRPO cũng là chỉ báo nhị phân bằng chứng chứa đáp án,
  đúng định nghĩa bài báo, không đo chất lượng suy luận trung gian.
- Retriever tầng B tự cài, lọc thời gian theo tiền tố ngày, thứ hạng có
  thể lệch nhỏ so với server FAISS tầng A.
- Adapter, checkpoint và tarball kết quả giữ ở Kaggle Output, không đưa
  vào repo. Repo giữ notebook, kế hoạch, báo cáo, summary và ảnh panel.
- Tổng giờ GPU tầng B khoảng 15,0 giờ trong trần 20 giờ, gồm phiên SFT
  khoảng 5,9 giờ, chẩn đoán khoảng 2,3 giờ, GRPO khoảng 6,5 giờ và các
  phiên fail ngắn. Chi phí 0 đồng, không Modal.

## 10. Kết luận Bài 2

- Ba mốc cùng mẫu: mô hình nền 0,270, SFT 0,470, GRPO 0,500. Hai giai
  đoạn huấn luyện của bài báo chạy được ở quy mô thu nhỏ trên GPU miễn
  phí, cổng từng giai đoạn hoạt động đúng quy trình, kể cả lượt trượt
  cổng do lỗi harness và lượt chẩn đoán sửa harness.
- Đóng góp đo chắc được là gói SFT quỹ đạo cộng harness đánh giá tầng
  B: +40 câu so mô hình nền, answered đầy đủ, định dạng ổn định; riêng
  adapter SFT đóng góp bao nhiêu trong +40 câu chưa tách được vì tầng
  A và tầng B khác cả retriever, lọc thời gian, prompt và observation. Đóng góp GRPO ở quy mô 40 bước là +6 câu, chưa đủ mẫu để
  kết luận ý nghĩa.
- Khoảng cách tới 0,855 của bài báo nằm ở quy mô và độ đa dạng quỹ đạo,
  full fine-tuning, quy mô RL và hai tập dữ liệu. Run thu nhỏ không tách
  được đóng góp của từng yếu tố.
- Bài 2 hoàn thành ở phạm vi thu nhỏ đã ghi. Báo cáo gửi thầy sau khi
  Triệu duyệt, không tự gửi.

## 11. Tài liệu tham khảo

- TKG-Thinker, EMNLP 2026, ACL Anthology tr. 3512-3533,
  DOI 10.18653/2026.emnlp-main.152, arXiv:2602.05818.
- Mã nguồn gốc `carryTatum/TKG-Thinker`, HEAD kiểm chứng `dde197c`.
  Kiểm chứng nguồn: `../docs/kiem-chung/tkg-thinker-verification-2026-11-12.md`.
- MULTITQ, nguồn HuggingFace `chenziyang/MultiTQ`, mã băm và corpus đã
  dựng 461.329 dòng trong `../data/README.md`.
- Kế hoạch và kết quả từng giai đoạn: `ke-hoach-tang-b.md`,
  `ke-hoach-chan-doan-tier-b.md`, `ke-hoach-grpo-tier-b.md`,
  `ket-qua-tier-b/bao-cao-sft-cong-gb3.md`,
  `ket-qua-tier-b/bao-cao-chan-doan-sft.md`,
  `ket-qua-tier-b/bao-cao-grpo.md`.
- Notebook: `kaggle-tkg-tier-b.ipynb`, `kaggle-tkg-tier-b-diagnostic.ipynb`,
  `kaggle-tkg-tier-b-grpo.ipynb`.
