# TKG-Thinker tầng B - GRPO thu nhỏ và đánh giá lại 200 câu (20/12/2026)

Run thu nhỏ, không so trực tiếp với 0,855 của bài báo. Lệch cấu hình ghi ở
`../ke-hoach-tang-b.md` mục 5 và `../ke-hoach-grpo-tier-b.md`. Không gửi thầy
khi Triệu chưa duyệt.

## Quy trình đã chạy

- Kaggle `letrieuzzzz/tkg-tier-b-grpo`, private, GPU T4 x2, Internet bật,
  phiên thành công, thời gian chạy 6 giờ 32 phút 34 giây (log 23.553,9 giây).
- Nạp adapter SFT từ notebook `tkg-tier-b`, harness sinh/parse đã sửa ở lượt
  chẩn đoán (`bao-cao-chan-doan-sft.md`). Cổng G-B3 đã đạt trước khi mở GRPO:
  SFT Hits@1 0,470 (94/200), answered 200/200.
- GRPO tự cài thu nhỏ: 40 bước, 160 prompt tập train không trùng ứng viên
  SFT, nhóm 4 rollout, reward theo công thức 5-8 của bài báo, LR 5e-06,
  checkpoint mỗi 10 bước (step 10/20/30/40), thời gian train 301,96 phút.
- W&B `24022750-vietnamnet/tkg-thinker`, run `6859ka4b` (TKG-B-GRPO-mini),
  log reward từng bước, Hits@1/EM/answered tích lũy khi đánh giá lại,
  RAM/VRAM. Năm file panel thật hậu tố `6859ka4b` có ở bản repo local
  `../hinh-anh/` nhưng chưa có trên GitHub, vì connector đẩy file chỉ
  nhận UTF-8; cần tải lên qua GitHub web hoặc git.
- Đầu ra Kaggle Output: `tier-b-grpo-results.tar.gz` 744,52 MB,
  `tier-b-grpo/adapter-grpo/` cùng checkpoint step 10/20/30/40,
  `eval200_grpo_raw.jsonl` 447,11 kB, `grpo_rollouts.jsonl` 155,02 kB,
  `summary-grpo.json`. Adapter và tarball không đưa vào repo.

## Số đo

Reward GRPO: trung bình 10 bước đầu 0,573125, 10 bước cuối 0,631875.
Bước cuối (step 39): reward_mean 0,4625, reward_min 0,2, reward_max 1,
correct_rate 0,3125, format_rate 1, answered_rate 1, mean_search 1,
loss -0,002744, grad_norm 0,133372, RAM 5,551 GB, VRAM 9,812 GB.
Reward dao động mạnh theo bước vì mỗi bước chỉ 4 prompt x 4 rollout.

Đánh giá lại đúng mẫu 200 câu tầng A (seed 42, phân tầng theo qtype),
81,78 phút:

| Chỉ số | GRPO | SFT harness sửa | Tầng A mô hình nền |
|---|---:|---:|---:|
| Hits@1 | 0,500 (100/200) | 0,470 (94/200) | 0,270 (54/200) |
| EM | 0,500 (100/200) | 0,470 (94/200) | 0,220 (44/200) |
| answered | 200/200 | 200/200 | 128/200 |
| mean_search | 1,0 | 1,0 | 2,385 |
| mean_invalid | 0,0 | 0,0 | chưa ghi |

Khoảng tin cậy Wilson 95% cho Hits@1: tầng A [0,2132; 0,3354],
SFT [0,4020; 0,5391], GRPO [0,4314; 0,5686]. GRPO hơn SFT 0,030 tuyệt đối
(+6 câu), hai khoảng chồng lấp lớn nên trên mẫu 200 câu chưa kết luận được
mức tăng có ý nghĩa thống kê; số này ghi là tăng điểm, không ghi là cải thiện
đã chứng minh. Notebook chọn giữ `adapter-grpo` theo quy tắc đã chốt trước
(kém mốc SFT 0,470 mới quay lui adapter-sft), không quay lui.

## Giới hạn đọc số

- mean_search vẫn 1,0 như SFT: adapter luôn gọi đúng một lượt `search_time`
  rồi trả lời, đúng mẫu quỹ đạo hẹp tự dựng, khác hành vi nhiều lượt của bài
  báo với quỹ đạo teacher GPT-4o. GRPO 40 bước không mở rộng hành vi search.
- Hits@1 bằng EM (100/200 cả hai): đáp án hoặc khớp nguyên văn đáp án vàng,
  hoặc sai hẳn.
- Retriever e5 tự cài trong notebook, lọc thời gian theo tiền tố ngày, thay
  server FAISS tầng A; so sánh cặp với tầng A không thuần một biến.
- GRPO thu nhỏ tự cài thay veRL 8xA800 của bài báo, 160 prompt/40 bước thay
  quy mô đầy đủ, QLoRA thay full fine-tune. Mọi số ghi nhãn run thu nhỏ.
- Tổng giờ GPU tầng B khoảng 15,0 giờ (khoảng 8,5 giờ tới trước GRPO cộng
  phiên GRPO 6,54 giờ), dưới trần 20 giờ. Chi phí 0 đồng, không Modal.

## Trạng thái

Tầng B thu nhỏ hoàn thành cả SFT và GRPO. Bước tiếp theo là báo cáo bài 2
đặt ba mốc tầng A, SFT, GRPO cạnh số bài báo kèm giải thích độ lệch, Triệu
duyệt rồi mới gửi thầy.
