# Kế hoạch tầng B TKG-Thinker - SFT LoRA + GRPO thu nhỏ

Trạng thái: đã chạy xong trên Kaggle, SFT 19/12/2026 và GRPO
20/12/2026, kết quả ở `ket-qua-tier-b/`. File này là hồ sơ kế hoạch
trước khi chạy. Notebook: `kaggle-tkg-tier-b.ipynb`.
Mốc so sánh tầng A (26/11/2026): Qwen2.5-7B-Instruct 4-bit NF4 chưa huấn luyện,
200 câu MULTITQ phân tầng seed 42, Hits@1 0,2700 (54/200), EM 0,2200 (44/200),
answered 128/200, trung bình 2,385 lượt search/câu, harness chạy 402,6 phút.
Bài báo SFT+GRPO đạt 0,855 trên toàn bộ test MULTITQ. Mọi số tầng B ghi nhãn
"run thu nhỏ", không so trực tiếp với 0,855.

## 1. Khả thi trên Kaggle T4 x2 miễn phí

| Hạng mục | Bài báo | Tầng B thu nhỏ | Căn cứ |
| --- | --- | --- | --- |
| Phần cứng | 8x A800 80 GB | 1x T4 16 GB cho huấn luyện, T4 thứ hai dự phòng | QLoRA 4-bit vừa 16 GB |
| Quỹ đạo SFT | 10.271 MULTITQ + 9.712 CronQuestions, teacher GPT-4o | 2.000 quỹ đạo MULTITQ tự dựng từ tập train, lọc bằng chứng chứa đáp án | Không dùng API trả phí |
| SFT | Full fine-tuning, 4 epoch, LR 1e-5, cutoff 8192, BF16 | QLoRA r=16, alpha=32, 2 epoch, LR 1e-4, max_len 4096, FP16 | T4 không có BF16 |
| RL | GRPO veRL, 80 bước, batch 256, 5 rollout, dữ liệu 5.001 + 5.230 | GRPO tự cài thu nhỏ, 40 bước, 4 prompt/bước, nhóm 4 rollout, 160 prompt | veRL + Ray + vLLM rủi ro cao trên T4 |
| Đánh giá | Toàn bộ test 54.584 câu | Đúng 200 câu tầng A, cùng seed và phân tầng | So sánh cặp với tầng A |

Bộ nhớ ước tính khi SFT: trọng số 4-bit khoảng 4 GB, adapter LoRA r=16 trên
7 module khoảng 40 triệu tham số trainable, optimizer AdamW khoảng 0,5 GB,
kích hoạt với gradient checkpointing, batch 1, chuỗi 4096 khoảng 2-4 GB.
Tổng dưới 10 GB, vừa một T4 16 GB.

Nút thắt chính là đánh giá: tầng A chạy tuần tự mất 402,6 phút cho 200 câu.
Notebook tầng B sinh theo lô 8 câu, giới hạn 256 token/lượt. Ước tính đánh giá
200 câu còn 1-2 giờ. Cổng khói thử ở mục 4 kiểm chứng ước tính này trước khi
chạy đủ.

## 2. Quy trình theo phiên, trần 20 giờ GPU

Trần đề xuất: tối đa 20 giờ phiên GPU Kaggle cho toàn bộ tầng B, chia 3-4 phiên,
checkpoint adapter sau mỗi giai đoạn, tải tarball kết quả cuối mỗi phiên.

| Phiên | Nội dung | Thời gian ước tính |
| --- | --- | --- |
| B1 | Setup, dựng corpus và index e5, retriever, dựng 2.000 quỹ đạo, SFT QLoRA 2 epoch, khói thử 20 câu | 4-6 giờ |
| B2 | Đánh giá SFT trên 200 câu tầng A, phân tích theo qtype | 1,5-2,5 giờ |
| B3 | GRPO 40 bước, 160 prompt, nhóm 4, checkpoint mỗi 10 bước | 2-4 giờ |
| B4 | Đánh giá GRPO trên 200 câu, bảng so sánh 3 mốc, biểu đồ | 1,5-2,5 giờ |
| Tổng | | 9-15 giờ, trong trần 20 giờ |

Ước tính SFT: 2.000 quỹ đạo x 2 epoch = 4.000 mẫu, độ dài trung bình dự kiến
1.500-2.500 token. Thông lượng QLoRA trên T4 dự kiến 800-1.500 token/giây,
tương đương 1,5-3,5 giờ. Số thật đo ở 25 bước đầu của phiên B1, vượt dự kiến
quá 1,5 lần thì giảm xuống 1.200 quỹ đạo hoặc 1 epoch.

Ước tính GRPO: 40 bước x 16 rollout = 640 quỹ đạo sinh mẫu, mỗi quỹ đạo tối đa
8 lượt. Sinh theo lô là phần tốn thời gian nhất, dự kiến 2-4 giờ.

## 3. Cấu hình chi tiết

Dựng quỹ đạo SFT:
- Nguồn: tập train MULTITQ (`chenziyang/MultiTQ`), không chạm tập test.
- Hạn ngạch theo qtype: equal 400, before_after 350, first_last 350,
  after_first 350, before_last 350, equal_multi 200. Tăng tỉ lệ hai loại yếu
  nhất ở tầng A (after_first 0/23, before_last 1/23).
- Mỗi quỹ đạo: think, plan, search_time bằng câu hỏi gốc, observation thật từ
  retriever e5 top-15 (giữ 8 tài liệu đầu trong quỹ đạo), think, answer.
- Lọc: chỉ giữ quỹ đạo mà bằng chứng truy hồi chứa đáp án vàng. Đây là bước
  lọc tương ứng rejection sampling của bài báo, nhưng quỹ đạo do chương trình
  dựng theo mẫu, không phải teacher GPT-4o sinh.
- Loss chỉ trên token trợ lý, che prompt và observation, đúng Eq. 1 của bài báo.

SFT QLoRA: r=16, alpha=32, dropout 0,05, 7 module tuyến tính, LR 1e-4 cosine,
warmup 0,03, gradient accumulation 8, batch hiệu dụng 8, 2 epoch, FP16,
gradient checkpointing. Checkpoint adapter cuối mỗi epoch.

Đánh giá: đúng 200 câu tầng A, seed 42, cùng hạn ngạch phân tầng, topk 15,
tối đa 8 lượt, sinh greedy, điểm subset và EM như harness tầng A. Báo cáo thêm
answered, số lượt search trung bình, Hits@1 theo qtype, loại đáp án, mức thời gian.

GRPO thu nhỏ:
- Prompt: 160 câu train không trùng tập ứng viên SFT.
- Nhóm 4 rollout/prompt, temperature 0,7, 40 bước tối ưu, LR 5e-6.
- Advantage tương đối theo nhóm, một lần cập nhật mỗi bước. Hệ số cắt PPO
  không kích hoạt vì tỉ lệ xác suất bằng 1 ở lần cập nhật duy nhất.
- Reward theo Eqs. 5-8 của bài báo: đúng đáp án nhận 1, trừ phạt format 0,4
  nếu sai format; sai đáp án nhận 0,2 format + 0,1 bằng chứng chứa đáp án,
  cộng fallback 0,1 khi cả đáp án và format đều sai.
- Checkpoint adapter mỗi 10 bước, giữ adapter SFT nguyên vẹn để quay lui.

## 4. Cổng dừng

| Cổng | Điều kiện | Hành động khi không đạt |
| --- | --- | --- |
| G-B1 quỹ đạo | Sau lọc còn tối thiểu 1.200 quỹ đạo | Dừng tầng B, chuyển dự phòng tầng A |
| G-B2 khói thử SFT | 20 câu đầu chạy xong, định dạng answer đạt tối thiểu 16/20, thời gian ngoại suy 200 câu dưới 3 giờ | Sửa định dạng một lần; vẫn không đạt thì dừng, báo cáo chẩn đoán |
| G-B3 vào GRPO | SFT Hits@1 tối thiểu 0,35 và answered tối thiểu 150/200 trên 200 câu | Không chạy GRPO, giữ kết quả SFT, chuyển dự phòng |
| G-B4 quota | Tổng giờ phiên GPU chạm 20 giờ | Dừng, đóng gói checkpoint và kết quả đã có |
| G-B5 GRPO suy thoái | Reward trung bình 10 bước cuối thấp hơn 10 bước đầu và đánh giá nhanh 50 câu thấp hơn SFT | Quay lui adapter SFT, ghi kết quả GRPO là không cải thiện |

Cùng một lỗi kỹ thuật sửa tối đa 3 lần. Hết quota, kẹt đăng nhập, phải đổi cấu
hình lớn thì dừng và báo rõ.

## 5. Lệch so với bài báo, ghi kèm mọi bảng số

1. Teacher GPT-4o thay bằng quỹ đạo tự dựng theo mẫu từ đáp án vàng tập train.
2. Chỉ MULTITQ, không có CronQuestions trong huấn luyện.
3. QLoRA r=16 thay full fine-tuning, 2 epoch thay 4, LR 1e-4 thay 1e-5,
   max_len 4096 thay cutoff 8192, FP16 thay BF16, mô hình nền 4-bit NF4.
4. Quỹ đạo một lượt search chính, bài báo có quỹ đạo nhiều lượt do teacher sinh.
5. GRPO tự cài thu nhỏ thay veRL, 40 bước và 160 prompt thay 80 bước,
   batch 256, 5 rollout; không có mô hình tham chiếu riêng, phạt KL xấp xỉ.
6. Đánh giá 200 câu mẫu phân tầng thay toàn bộ 54.584 câu test.
7. Retriever e5-base-v2 top-15, ngân sách 8 lượt, hệ số reward giữ đúng bài báo.

## 6. Biểu đồ sinh thật trên W&B

Dự án W&B `tkg-thinker`, run theo giai đoạn: `TKG-B-SFT-QLoRA`,
`TKG-B-eval-SFT`, `TKG-B-GRPO-mini`, `TKG-B-eval-GRPO`. Log trong lúc chạy:
- SFT: `sft/loss`, `sft/lr`, `sft/grad_norm` theo bước tối ưu.
- Đánh giá: `eval/hits_at_1_cum`, `eval/em_cum`, `eval/answered_cum` theo số câu.
- GRPO: `grpo/reward_mean`, `grpo/reward_max`, `grpo/loss`, `grpo/grad_norm` theo bước.
- Hệ thống: RAM, VRAM qua panel mặc định của W&B.

Sau khi đủ số, trích ảnh panel có ý nghĩa vào `hinh-anh/`, lập cột Hits@1 theo
qtype cho ba mốc tầng A, SFT, GRPO và nhiệt đồ qtype x cấu hình từ dữ liệu từng
câu thật. Không tự vẽ biểu đồ từ số tổng hợp.

## 7. Phương án dự phòng đào sâu tầng A

Kích hoạt khi cổng G-B1, G-B3 hoặc G-B4 không đạt:
- Thêm 200 câu CronQuestions phân tầng theo loại câu hỏi, mô hình nền 4-bit NF4,
  retriever và harness như tầng A. Cần dựng corpus CronQuestions dạng bộ năm
  khoảng thời gian, kiểm chứng định dạng trước khi chạy.
- Phân tích lỗi theo qtype trên cả hai tập, đối chiếu ablation bài báo:
  bỏ SFT giảm 26,4 điểm MULTITQ và 25,5 điểm CronQuestions, bỏ temporal
  retriever giảm 39,7 điểm MULTITQ nhưng chỉ 7,2 điểm CronQuestions.
- Thời gian dự kiến 3-5 giờ gồm dựng corpus và đánh giá theo lô.

## 8. Đầu ra

- Adapter SFT, adapter GRPO, tarball kết quả từng phiên.
- Bảng ba mốc tầng A, SFT, GRPO trên cùng 200 câu, kèm khoảng tin cậy Wilson.
- Ảnh biểu đồ W&B trong `hinh-anh/`, báo cáo Bài 2 sau khi đủ số.
- Không gửi thầy khi Triệu chưa duyệt.
