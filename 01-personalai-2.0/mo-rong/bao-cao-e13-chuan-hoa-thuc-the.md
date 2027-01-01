# E1.3 Chuẩn hóa thực thể trên đồ thị đóng băng E1.2

Notebook Kaggle private `personalai-e13-entity-normalization`, GPU T4 x2.
Đầu vào: output E1.2 rerun, đồ thị `hotpotqa_e12_frozen_100q`,
graph_sha256 `218ea563ed0b2b4602d5bb5ded16aa7a4b2e66db633800d3efbcac8772d152e7`,
5.376 đỉnh (object 3.460, hyper 1.717, episodic 199), 13.331 cạnh.
Embedding `intfloat/multilingual-e5-large`, chặn ứng viên theo tên chuẩn
hóa: 17.445 cặp ứng viên, 8.913 cặp cosine từ 0,80.
W&B project `personalai-2.0`: pha A run `es2mf5b3`, pha B run `a3jy645m`.

## Pha A: ngưỡng cosine thuần trượt cổng

| Ngưỡng | Cặp ứng viên | Đỉnh mất khi gộp thử | Cụm lớn nhất | Precision chấm tay |
|---:|---:|---:|---:|---:|
| 0,85 | 4.511 | 2.120 | 1.428 | 43/150 = 0,2867 |
| 0,90 | 1.597 | 1.218 | 188 | 42/100 = 0,42 |
| 0,95 | 284 | 263 | 7 | 35/50 = 0,70 |

Mẫu chấm tay pha A 150 cặp phân tầng 50/50/50 theo dải cosine
0,95 trở lên, 0,90-0,95, 0,85-0,90; verdict nghiêm theo cùng thực thể,
ghi ở `du-lieu-e13/hand_sample_verdicts_phasea.csv`. Precision dưới cổng
0,9 ở mọi ngưỡng nên không gộp theo cosine thuần. Lỗi chính: cặp ngày
tháng và số khác nhau, tên chung chung gộp với tên riêng, thể loại gộp
với tác phẩm, và gộp bắc cầu làm cụm phình tới 1.428 đỉnh ở ngưỡng 0,85.

## Luật gộp siết chặt và cổng

Luật v2: dãy số trong hai tên phải khớp, và một trong các điều kiện:
tên chuẩn hóa bằng nhau (20 cặp), tập token bằng nhau (2), tập token bỏ
s cuối bằng nhau (9), tập con chỉ khác từ dừng (50), tiền tố kèm cosine
từ 0,97 (19), cosine từ 0,99 (2). Tổng 102 cặp qua luật, toàn bộ được
chấm tay (`du-lieu-e13/hand_sample_verdicts.csv`): 94 đúng, 8 sai,
precision 0,9216, Wilson 95% [0,8528; 0,9597]. Cổng precision từ 0,9
trên tối thiểu 100 cặp: đạt. Tám cặp sai gồm các cặp phạm vi khác nhau
như `new york`/`new york city`, `black comedy`/`black comedy film`,
`tysons corner center`/`tysons corner`, `3%`/`3`.

## Đồ thị đã chuẩn hóa

95 cụm nhiều đỉnh, cụm lớn nhất 3 đỉnh, 101 đỉnh thực thể gộp mất,
1 cạnh tự vòng bị bỏ, 0 cạnh trùng gộp thêm. Đỉnh 5.376 xuống 5.275
(object 3.460 xuống 3.359; hyper 1.717 và episodic 199 giữ nguyên),
cạnh 13.331 xuống 13.330. Đồ thị `hotpotqa_e13_normalized_100q`,
graph_sha256 `fec3225719b23b061fd3d4210beafd32758ccd53ab8e89aa0afc586421a2ac74`,
nodes_sha256 `bd675ec3c1c621c4e7578b89ea17a9d36431fe1cad92f4cd2ee5323bd8620d87`,
edges_sha256 `3e6a2be5e3e82f8c5b7489b8d21870059e45758ad3418dd4772dfd559c95a1a4`,
kiểm chứng lại trên file tải về khớp manifest. Bảng đỉnh/cạnh, cụm,
cặp qua luật, summary và manifest ở `du-lieu-e13/`.

Recall gộp không đo trực tiếp ở E1.3: luật chặt chỉ gộp 101/3.460 đỉnh
thực thể (2,9%), nhiều biến thể tên thật dưới ngưỡng cosine hoặc ngoài
luật chuỗi vẫn chưa gộp. Hiệu quả đo ở E1.4, QA một biến trên đồ thị
gốc và đồ thị đã chuẩn hóa, cùng 100 câu, cùng cấu hình QA.
