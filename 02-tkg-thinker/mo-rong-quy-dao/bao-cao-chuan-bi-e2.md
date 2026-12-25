# Chuẩn bị mở rộng TKG quỹ đạo nhiều lượt (E2.1-E2.3, phần không GPU)

Ngày: 20/12/2026. Trần phiên GPU tuần này: tối đa 10 giờ, hạn mức còn
khoảng 12,8 giờ. Chưa chạy GPU trong giai đoạn này.

## 1. Dữ liệu từng câu ba mốc (E2.1)

Tầng A có dữ liệu từng câu trong repo
(`ket-qua-tier-a/tier-a-results/results.jsonl`, 200 dòng). SFT và GRPO
chỉ có summary trong repo; dữ liệu từng câu
`eval200_raw.jsonl` và `eval200_grpo_raw.jsonl` còn trên Kaggle Output
của notebook `tkg-tier-b-diagnostic` và `tkg-tier-b-grpo`, chưa tải về.
Không suy số theo loại câu hỏi cho SFT/GRPO khi chưa có file.

| Mốc | Hits@1 | Wilson 95% | Answered | Mean search |
|---|---:|---|---:|---:|
| Tầng A | 54/200 = 0,270 | [0,2132; 0,3354] | 128/200 | 2,385 |
| SFT harness sửa | 94/200 = 0,470 | [0,4020; 0,5391] | 200/200 | 1,0 |
| GRPO | 100/200 = 0,500 | [0,4314; 0,5686] | 200/200 | 1,0 |

Hits@1 tầng A theo loại câu hỏi, từ dữ liệu từng câu:

| Loại | Hits | n | Hits@1 | Answered |
|---|---:|---:|---:|---:|
| equal | 29 | 63 | 0,4603 | 48 |
| before_after | 14 | 41 | 0,3415 | 36 |
| first_last | 6 | 38 | 0,1579 | 20 |
| after_first | 0 | 23 | 0,0000 | 6 |
| before_last | 1 | 23 | 0,0435 | 10 |
| equal_multi | 4 | 12 | 0,3333 | 8 |

Kiểm định cặp SFT-GRPO chưa tính được: thiếu dữ liệu từng câu. Từ hai
biên 94/200 và 100/200, p McNemar chính xác có thể nằm trong
[0,0312; 0,7197] tùy số câu bất đồng, nên chưa kết luận ý nghĩa.
Script `phan-tich-ba-moc.py` tính bảng theo loại câu và kiểm định cặp
ngay khi có hai file raw; notebook E2.3 cũng tự tính kiểm định cặp nếu
gắn Output chứa hai file raw làm Input. Kết quả máy đọc: `ba-moc.json`.

## 2. Quỹ đạo nhiều lượt (E2.2)

Script `build_trajectories_multiturn.py` dựng trên CPU từ MULTITQ train
và corpus 461.329 dòng, truy xuất TF-IDF có lọc thời gian, 3 phút 55
giây. File `trajectories-multiturn.jsonl`: 1.200 quỹ đạo, 2,5 MB,
SHA-256 `3b34e0d5e9b7841925dd4c2f3444de84675e1c3ba5855f8df39c41c9ad92d65e`.

Cân bằng: đúng 200 quỹ đạo mỗi loại equal, before_after, first_last,
after_first, before_last, equal_multi. After_first và before_last tăng
từ 68 và 73 quỹ đạo ở tầng B cũ lên 200 mỗi loại. Số ứng viên phải thử
để đủ quota: equal 212, before_after 253, first_last 233,
after_first 383, before_last 567, equal_multi 258.

Mỗi quỹ đạo có 2 lượt tìm kiếm, observation 5 tài liệu mỗi lượt, loss
che observation khi huấn luyện. Phân bố công cụ lượt 2:
search_specific 400, search_before 341, search_after 341,
search_between 118; cộng search_time 1.200 ở lượt 1, đủ năm công cụ.
Theo loại: after_first dùng search_after 200/200, before_last dùng
search_before 200/200, equal và equal_multi dùng search_specific
200/200, before_after dùng search_between 118, search_before 47,
search_after 35, first_last dùng search_after 106, search_before 94.

Thời gian neo lượt 2 lấy từ ngày ghi trong câu hỏi ở 341/1.200 quỹ đạo;
859/1.200 dùng thời gian tài liệu chứa đáp án vàng làm neo oracle
(after_first và before_last toàn bộ, vì câu hỏi không ghi ngày).
Đếm trực tiếp trường `anchor_source` trong
`trajectories-multiturn.jsonl`:

| Loại câu | Neo oracle | Neo từ câu hỏi | Tổng |
| --- | ---: | ---: | ---: |
| equal | 97 | 103 | 200 |
| before_after | 50 | 150 | 200 |
| first_last | 200 | 0 | 200 |
| after_first | 200 | 0 | 200 |
| before_last | 200 | 0 | 200 |
| equal_multi | 112 | 88 | 200 |
| Tổng | 859 | 341 | 1.200 |
Đây là lệch cần ghi rõ: quỹ đạo dạy định dạng công cụ và cách thu hẹp
khoảng thời gian, nhưng neo oracle có thể không khớp neo mô hình tự
sinh khi đánh giá. Ghi thẳng mức độ: đây là rò rỉ nhãn trong dữ liệu
huấn luyện. Neo lượt 2 của after_first là thời gian tài liệu chứa đáp
án vàng trừ 1 ngày, của before_last và một nhánh first_last là cộng
1 ngày, equal và equal_multi khi câu hỏi không ghi ngày dùng chính
ngày của tài liệu chứa đáp án, before_after khi thiếu ngày dùng
khoảng cộng trừ 365 ngày quanh thời gian đó; toàn bộ 200 quỹ đạo
after_first, 200 before_last và 200 first_last đều neo oracle. Phần
think mẫu không dạy suy ra neo từ observation lượt 1, chỉ khẳng định
sẵn loại câu hỏi và độ hạt thời gian, nên khi đánh giá mô hình không
có cách hợp lệ để sinh đúng neo sát đáp án như lúc huấn luyện; kỳ
vọng cải thiện after_first, before_last từ quỹ đạo này phải hạ tương
ứng, quỹ đạo chỉ chắc dạy định dạng công cụ. Lọc quỹ đạo và chọn
thời gian tài liệu chứa đáp án dùng contains_gold khớp chuỗi con, nên
tài liệu chứa đáp án như một phần của tên khác cũng được tính là chứa
đáp án. Chỉ giữ quỹ đạo khi observation lượt 2 chứa đáp án
vàng. Kiểm tra tự động 1.200/1.200 đạt: đủ 2 observation, đủ thẻ công
cụ, thẻ answer chứa đáp án vàng đầu tiên. Đọc tay mẫu after_first và
before_last: observation lượt 1 chứa sự kiện tham chiếu, lượt 2 thu hẹp
đúng phía thời gian, tài liệu chứa đáp án nằm trong observation lượt 2.
Độ dài assistant trung bình 1.780 ký tự, tối đa 2.654 ký tự.

Khác tầng B cũ: truy xuất dựng quỹ đạo là TF-IDF trên CPU thay cho
retriever e5 trên Kaggle, observation 5 tài liệu thay vì 8. Đánh giá
vẫn dùng retriever e5 và observation 5 tài liệu cho khớp huấn luyện.

## 3. Notebook SFT và đánh giá (E2.3)

`02-tkg-thinker/kaggle-tkg-multiturn-sft.ipynb`, 17 cell, cú pháp đạt.
Quy trình một phiên: tải quỹ đạo từ repo kèm kiểm SHA-256, dựng corpus
và index e5, SFT QLoRA r=16 alpha=32 dropout 0,05, 2 epoch,
grad_accum 8, LR 1e-4, BF16, che loss observation, checkpoint mỗi
epoch, tracking W&B run `TKG-E2-multiturn-SFT` loss theo bước. Sau SFT:
`model.eval()`, khói thử 20 câu batch 1 lưu đầu ra thô từng lượt, cổng
answered tối thiểu 16/20. Đạt cổng mới đánh giá đúng 200 câu tầng A
batch 4, lưu raw, Hits@1 và EM tích lũy, mean_search tích lũy lên W&B,
bảng theo loại câu hỏi, phân bố công cụ, Wilson 95%, so mốc SFT 94/200
và GRPO 100/200, kiểm định cặp McNemar nếu gắn raw cũ làm Input.
Không đạt cổng khói thử: dừng, giữ raw và adapter, không chạy 200 câu.

Ước tính giờ GPU một phiên, dựa trên số đo tầng B cũ (SFT 321 bước
315,6 phút, đánh giá 200 câu batch 4 81,8-121,1 phút, khói thử 20 câu
10,4 phút):

| Giai đoạn | Ước tính |
|---|---:|
| Cài đặt, corpus, index e5 | 0,5 giờ |
| SFT 300 bước, chuỗi dài hơn do 2 observation | 5,5-6,5 giờ |
| Khói thử 20 câu | 0,3 giờ |
| Đánh giá 200 câu, mean_search dự kiến khoảng 2 | 1,5-2,5 giờ |
| Tổng | 7,8-9,8 giờ, trong trần 10 giờ |

Điểm dừng an toàn: checkpoint adapter sau epoch 1 và epoch 2; nếu SFT
vượt 6,5 giờ vẫn chưa xong epoch 2, dừng ở checkpoint epoch 1 và chỉ
chạy khói thử trong phiên này, đánh giá 200 câu chuyển phiên sau đặt
lại hạn mức 26/12.

## 4. Còn thiếu trước khi chạy

1. Tải `eval200_raw.jsonl` và `eval200_grpo_raw.jsonl` từ Kaggle Output
   về repo để hoàn tất E2.1 và kiểm định cặp ba mốc.
2. Gắn Kaggle Secret `WANDB_API_KEY` hiện có, GPU T4 x2, Internet bật.
3. Tùy chọn gắn Output chẩn đoán và GRPO làm Input để notebook tính
   kiểm định cặp ngay trong phiên.
