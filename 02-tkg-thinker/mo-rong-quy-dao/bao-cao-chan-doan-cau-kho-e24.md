# Chẩn đoán 46 câu khó after_first, before_last (E2.4) - 20/12/2026

Notebook Kaggle `tkg-e24-hard-diag` Version 2, GPU T4 x2, phiên 1 giờ 3 phút
(3.798,3 giây), W&B run `paxapk74` dự án `tkg-thinker`. Đầu vào: ba Output
`tkg-multiturn-sft`, `tkg-tier-b-diagnostic`, `tkg-tier-b-grpo`.

## Kiểm định cặp trên cùng 200 câu

| So sánh | Thắng - thua | McNemar p |
|---|---|---|
| Quỹ đạo nhiều lượt (0,610) so SFT một lượt (0,470) | 37 - 9 | 4,056e-05 |
| Quỹ đạo nhiều lượt (0,610) so GRPO (0,500) | 30 - 8 | 0,000472 |

Cả hai chênh lệch có ý nghĩa thống kê trên mẫu 200 câu.

## Hai điều kiện chẩn đoán trên 46 câu khó

Tập con: after_first 23 câu, before_last 23 câu. Mốc quỹ đạo nhiều lượt
4/46 hits.

| Điều kiện | Hits | Answered | Ghi chú |
|---|---|---|---|
| Ngân sách tối thiểu 3 lượt tìm | 1/46 | 16/46 | mean_search 2,37; ép tìm thêm làm mô hình không trả lời, 196 hành động answer_too_early |
| Bằng chứng oracle lượt 2 | 7/46 | 46/46 | mean_search 2,0; nhãn oracle, không so điểm mốc |

## Kết luận

- Ép ngân sách tìm kiếm không sửa được hai loại câu khó, còn làm mất khả
  năng trả lời.
- Cấp bằng chứng đúng chỉ nâng 4/46 lên 7/46. Nút thắt nằm cả ở truy
  hồi/neo thời gian và suy luận mốc cực trị.
- Bước nặng tiếp theo (GRPO trên adapter nhiều lượt, ablation reward, SFT
  sửa neo) chờ hạn mức Kaggle đặt lại 07:00 26/12/2026.
