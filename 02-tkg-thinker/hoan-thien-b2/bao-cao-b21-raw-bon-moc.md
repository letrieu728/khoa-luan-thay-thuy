# B2.1 - Raw từng câu bốn mốc TKG, bảng theo loại câu, paired test

Cùng 200 câu (quid chung 200/200). Hit tính lại từ pred/gold từng câu
(subset, chuẩn hóa thường); Tier A dùng hit_subset. Số khớp báo cáo đã
có ở cả bốn mốc, cổng B2.1 đạt. GPU: 0 giờ (notebook CPU
tkg-b21-raw-grpo-multiturn trích raw GRPO/multiturn từ Output Kaggle,
W&B run B2.1-raw-grpo-multiturn id ut6x7bfp, project tkg-thinker).
Quota Kaggle kiểm chứng 02/01/2027: hiển thị 30h/30h còn đủ (đã reset).

## Bốn mốc

| Mốc | Hits | Hits@1 | Wilson 95% |
|---|---|---|---|
| Tier A (base, eval only) | 54/200 | 0,270 | [0,213; 0,335] |
| SFT một lượt | 94/200 | 0,470 | [0,402; 0,539] |
| GRPO trên SFT một lượt | 100/200 | 0,500 | [0,431; 0,569] |
| SFT quỹ đạo nhiều lượt (E2) | 122/200 | 0,610 | [0,541; 0,675] |

## Hits@1 theo loại câu (hits/n)

| Loại | n | Tier A | SFT | GRPO | Nhiều lượt |
|---|---|---|---|---|---|
| after_first | 23 | 0/23 (0,000) | 2/23 (0,087) | 2/23 (0,087) | 2/23 (0,087) |
| before_after | 41 | 14/41 (0,341) | 13/41 (0,317) | 17/41 (0,415) | 22/41 (0,537) |
| before_last | 23 | 1/23 (0,043) | 0/23 (0,000) | 0/23 (0,000) | 2/23 (0,087) |
| equal | 63 | 29/63 (0,460) | 43/63 (0,683) | 46/63 (0,730) | 58/63 (0,921) |
| equal_multi | 12 | 4/12 (0,333) | 4/12 (0,333) | 3/12 (0,250) | 6/12 (0,500) |
| first_last | 38 | 6/38 (0,158) | 32/38 (0,842) | 32/38 (0,842) | 32/38 (0,842) |

after_first và before_last đứng ở 0,087 cả ba mốc huấn luyện: lỗi neo
cực trị chưa được sửa bởi SFT/GRPO hiện tại, là đích của B2.2. Lưu ý
mốc nhiều lượt chứa neo oracle trong quỹ đạo huấn luyện (rò nhãn đã
ghi ở báo cáo E2), không so như cùng điều kiện với mốc sửa neo B2.2.

## Paired test (McNemar exact, cùng 200 câu)

Win/loss tính theo mốc đứng trước so mốc đứng sau.

| Cặp | Win | Loss | Hòa | p |
|---|---|---|---|---|
| Tier A vs SFT | 20 | 60 | 120 | <0,0001 |
| Tier A vs GRPO | 17 | 63 | 120 | <0,0001 |
| Tier A vs nhiều lượt | 11 | 79 | 110 | <0,0001 |
| SFT vs GRPO | 2 | 8 | 190 | 0,1094 |
| SFT vs nhiều lượt | 9 | 37 | 154 | <0,0001 |
| GRPO vs nhiều lượt | 8 | 30 | 162 | 0,0005 |

GRPO hơn SFT một lượt 6 câu nhưng paired p=0,1094, chưa ngoài nhiễu
ở n=200. Mốc nhiều lượt hơn GRPO 22 câu, p=0,0005, kèm giới hạn neo
oracle nêu trên.

## Dữ liệu

- du-lieu-b21/eval200_sft_raw.jsonl: raw đầy đủ SFT một lượt tải từ
  Output tkg-tier-b-diagnostic.
- du-lieu-b21/eval200_grpo_compact.jsonl,
  eval200_multiturn_compact.jsonl: bản rút gọn từng câu
  (quid/qtype/gold/pred/hit/n_search) trích từ Output
  tkg-tier-b-grpo và tkg-multiturn-sft; raw đầy đủ còn trên Kaggle
  (output gốc 449-745 MB kèm adapter).
- du-lieu-b21/summary-b21.json: bảng trên dạng máy đọc.
- Raw Tier A: ket-qua-tier-a/tier-a-results/results.jsonl.

Bước kế tiếp B2.2: SFT sửa neo không rò nhãn, ước 6-8 giờ GPU trong
quota 30h hiện tại, chừa đệm lỗi 20%.
