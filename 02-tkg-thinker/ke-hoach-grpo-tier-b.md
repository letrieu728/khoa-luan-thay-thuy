# Kế hoạch GRPO tầng B TKG-Thinker (20/12/2026)

Trạng thái: đã chạy xong 20/12/2026, GRPO 40 bước Hits@1 0,500
(100/200), answered 200/200. Kết quả ở `ket-qua-tier-b/bao-cao-grpo.md`
và báo cáo Bài 2. Kế hoạch dưới đây giữ nguyên làm hồ sơ trước khi chạy.
Notebook: `kaggle-tkg-tier-b-grpo.ipynb`.
Cổng G-B3 đã đạt ở lượt chẩn đoán: SFT harness sửa Hits@1 0,470 (94/200),
answered 200/200, báo cáo `ket-qua-tier-b/bao-cao-chan-doan-sft.md`.
Mốc quay lui: adapter-sft, Hits@1 0,470.

## Cấu hình

- Nạp adapter-sft từ Output notebook `tkg-tier-b` Version 2 làm Input,
  gắn Secret `WANDB_API_KEY`, GPU T4 x2, Internet bật, Save & Run All.
- Harness giữ nguyên bản đã sửa của notebook chẩn đoán: `model.eval()` khi
  sinh, BF16, mô hình nền 4-bit NF4, dừng ở thẻ đóng search/answer, parser
  `ast.literal_eval`, observation sửa lỗi, tối đa 8 lượt, retriever e5
  top-15, observation 8 tài liệu.
- Prompt GRPO: 160 câu tập train MULTITQ không trùng 6.000 ứng viên SFT
  (đọc `sft_candidate_quids.json` trong Input, loại trùng theo quid),
  xáo trộn seed 44, không chạm tập test.
- 40 bước tối ưu, mỗi bước 4 prompt, nhóm 4 rollout/prompt, tổng 640
  rollout. Sinh mẫu temperature 0,7, top_p 0,95, `max_new_tokens` 320/lượt.
- Advantage tương đối theo nhóm 4 rollout cùng prompt, chuẩn hoá trung bình
  và độ lệch chuẩn nhóm. Một lần cập nhật mỗi bước nên tỉ lệ xác suất bằng
  1, hệ số cắt PPO không kích hoạt. Không có mô hình tham chiếu, không phạt
  KL, LR 5e-6 giữ bước cập nhật nhỏ. Lệch này ghi kèm bảng số.
- Loss chỉ trên token mô hình tự sinh (think, plan, thẻ search, answer),
  che prompt và observation bằng offset mapping. Cập nhật từng rollout,
  gradient checkpointing, cắt grad_norm 1,0.
- Checkpoint adapter mỗi 10 bước: `adapter-grpo-step10/20/30/40`, adapter
  cuối `adapter-grpo`. Adapter SFT trong Input giữ nguyên để quay lui.

## Reward theo công thức 5-8 của bài báo

- Đáp án đúng (khớp nguyên văn đáp án vàng sau chuẩn hoá chữ thường):
  reward = 1 - 0,4 nếu sai format, ngược lại 1.
- Đáp án sai: reward = 0,2 nếu đúng format, cộng 0,1 nếu bằng chứng truy
  hồi chứa đáp án vàng, cộng fallback 0,1 khi cả đáp án và format đều sai.
- Format đúng: có thẻ think, plan, ít nhất một thẻ search hợp lệ và thẻ
  answer đóng đúng, không action invalid.

## Tracking W&B

Dự án `tkg-thinker`, run `TKG-B-GRPO-mini`. Log trong lúc chạy theo bước:
`grpo/reward_mean`, `grpo/reward_max`, `grpo/reward_min`,
`grpo/format_rate`, `grpo/correct_rate`, `grpo/answered_rate`,
`grpo/loss`, `grpo/grad_norm`, `grpo/lr`, `grpo/mean_search`,
`grpo/vram_gb`, `grpo/ram_gb`. Đánh giá sau GRPO log
`eval_grpo/hits_at_1_cum`, `eval_grpo/em_cum`, `eval_grpo/answered_cum`,
`eval_grpo/n_done` theo số câu. RAM/VRAM hệ thống qua panel mặc định W&B.
Biểu đồ sinh thật trên W&B từ log từng bước, không vẽ lại từ số tổng hợp.

## Đánh giá sau GRPO và quay lui

- Đánh giá lại đúng mẫu 200 câu tầng A, seed 42, lô 4 câu, sinh greedy,
  cùng harness. Lưu đầu ra thô `eval200_grpo_raw.jsonl`, rollout từng bước
  `grpo_rollouts.jsonl`, summary `summary-grpo.json`.
- So với mốc SFT Hits@1 0,470, answered 200/200. GRPO kém hơn mốc SFT thì
  kết luận GRPO không cải thiện, chọn adapter-sft làm adapter cuối, ghi rõ
  trong summary trường `chosen_adapter`. GRPO bằng hoặc hơn thì chọn
  adapter-grpo.
- Đóng gói `tier-b-grpo-results.tar.gz` gồm summary, rollout, raw đánh giá
  và adapter-grpo.

## Thời gian và trần GPU

Tổng giờ GPU tầng B đã dùng khoảng 8,5 giờ, trần 20 giờ, còn khoảng
11,5 giờ. Ước tính phiên GRPO: dựng corpus và index e5 khoảng 50 phút như
lượt chẩn đoán, 640 rollout sinh mẫu và 40 bước cập nhật khoảng 1-2 giờ,
đánh giá 200 câu khoảng 2 giờ theo số đo lượt chẩn đoán 121,14 phút.
Tổng ước tính 4-5 giờ, trong trần. Cùng một lỗi kỹ thuật sửa tối đa 3 lần.
Chi phí 0 đồng, không Modal. Không gửi thầy khi Triệu chưa duyệt.
