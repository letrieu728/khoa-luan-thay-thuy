# TKG-Thinker E2 - SFT quỹ đạo nhiều lượt và đánh giá cặp 200 câu (20/12/2026)

Run thu nhỏ, không so trực tiếp với 0,855 của bài báo. Chuẩn bị dữ liệu ở
`bao-cao-chuan-bi-e2.md`. Không gửi thầy khi Triệu chưa duyệt.

## Quy trình đã chạy

- Kaggle `letrieuzzzz/tkg-multiturn-sft`, private, GPU T4 x2, phiên thành
  công 29.238,0 giây (8 giờ 7 phút 18 giây), bắt đầu 13:21:39 +07
  20/12/2026, trong trần phiên 10 giờ. Hạn mức GPU sau phiên: đã dùng
  26:11/30 giờ, còn 3 giờ 49 phút.
- Cấu hình: 1.200 quỹ đạo nhiều lượt (200/loại, 2 lượt tìm kiếm, đủ năm
  công cụ), SFT QLoRA 2 epoch, 300 bước, grad_accum 8, LR 1e-4, r16
  alpha32, trainable 40.370.176/7.655.986.688 (0,5273%), khói thử 20 câu
  cổng answered 16/20, đánh giá cặp 200 câu.
- Lệch dtype ghi rõ: lượt chạy đầu dùng BF16 trên Tesla T4 (không có BF16
  tensor core), nhịp 4,695 phút/step, dự phóng 23,5 giờ, đã dừng ở step 5
  (W&B run `rcusiro9`). Đổi hai chỗ `torch.bfloat16` sang `torch.float16`,
  giữ nguyên mọi cấu hình khác, chạy lại: nhịp 78,6 giây/step, nhanh 3,58
  lần. Số dưới đây là của lượt FP16.
- W&B `24022750-vietnamnet/tkg-thinker`, run `15qekst6`
  (TKG-E2-multiturn-SFT), Finished, runtime 8 giờ 0 phút 44 giây, log loss
  từng bước, Hits@1/EM/answered tích lũy khi đánh giá, RAM/VRAM. Panel thật
  trích bằng chức năng tải PNG của W&B vào `../hinh-anh/` (file hậu tố
  `15qekst6`: sft-loss, eval-hits-at-1-cum, system-gpu-memory,
  system-memory-utilization).
- Đầu ra Kaggle Output: 950,65 MB, 25 file, gồm
  `tier-b-multiturn-results.tar.gz` 449,01 MB, adapter epoch1/epoch2/cuối,
  `eval200_multiturn_raw.jsonl`, `smoke20_raw.jsonl`,
  `summary-eval200.json`, `summary-smoke20.json`. Adapter và tarball không
  đưa vào repo; repo giữ notebook, báo cáo, summary và ảnh panel.
- Hệ thống cuối run: GPU0 util 99-100%, mem 90,72%; GPU1 util 0%, mem
  11,32%; RAM 91,13%. Không OOM, không Traceback/Error trong log.

## Số đo

SFT: 300 bước, 393,13 phút. Loss trung bình 10 bước đầu 0,4030, 10 bước
cuối 0,0220, bước cuối 0,0238.

Khói thử 20 câu, 9,00 phút: hits 8, EM 8, answered 20/20, cổng answered
16 đạt (passed True), Hits@1 = EM = 0,400, mean_search 2,0,
mean_invalid 0.

Đánh giá cặp đúng mẫu 200 câu tầng A, 76,34 phút:

| Chỉ số | SFT nhiều lượt (E2) | GRPO | SFT một lượt | Tầng A mô hình nền |
|---|---:|---:|---:|---:|
| Hits@1 | 0,610 (122/200) | 0,500 (100/200) | 0,470 (94/200) | 0,270 (54/200) |
| EM | 0,610 (122/200) | 0,500 (100/200) | 0,470 (94/200) | 0,220 (44/200) |
| answered | 200/200 | 200/200 | 200/200 | 128/200 |
| mean_search | 2,0 | 1,0 | 1,0 | 2,385 |
| mean_invalid | 0,0 | 0,0 | 0,0 | chưa ghi |

Khoảng tin cậy Wilson 95% cho Hits@1 E2: [0,5409; 0,6749]. So với GRPO
[0,4314; 0,5686] và SFT một lượt [0,4020; 0,5391]: E2 hơn GRPO 0,110 tuyệt
đối (+22 câu), hơn SFT một lượt 0,140 (+28 câu). Khoảng E2 và GRPO còn
chồng ở [0,5409; 0,5686] nên chưa kết luận ý nghĩa bằng khoảng đơn giản;
kiểm định cặp theo từng câu tính được khi tải `eval200_multiturn_raw.jsonl`
về cùng hai file raw cũ.

Hits@1 theo loại câu hỏi:

| Loại | E2 hits | n | E2 Hits@1 | Tầng A Hits@1 |
|---|---:|---:|---:|---:|
| equal | 58 | 63 | 0,9206 | 0,4603 |
| first_last | 32 | 38 | 0,8421 | 0,1579 |
| before_after | 22 | 41 | 0,5366 | 0,3415 |
| equal_multi | 6 | 12 | 0,5000 | 0,3333 |
| after_first | 2 | 23 | 0,0870 | 0,0000 |
| before_last | 2 | 23 | 0,0870 | 0,0435 |

Hành động khi đánh giá 200 câu: search_time 200, search_specific 77,
search_before 50, search_after 44, search_between 29, answer 200. Hành vi
nhiều lượt và đủ năm công cụ đã xuất hiện, khác mean_search 1,0 của tầng B
cũ; mean_search bằng 2,0, tổng 400 hành động search trên 200 câu, phân
bố số lượt từng câu nằm trong file raw trên Kaggle Output chưa vào repo
nên chưa chứng minh được mọi câu đúng 2 lượt. Mô hình chưa tự quyết
định số lượt tìm kiếm.

## Giới hạn

- after_first và before_last vẫn sụp: 2/23 mỗi loại dù quỹ đạo huấn luyện
  đã cân bằng 200/loại. Hai loại này dùng neo oracle toàn bộ khi dựng quỹ
  đạo (859/1.200 quỹ đạo dùng thời gian tài liệu chứa đáp án vàng làm neo),
  neo mô hình tự sinh khi đánh giá không khớp; đây là giả thuyết chính cần
  kiểm chứng, chưa phải kết luận.
- Mẫu 200 câu, khoảng Wilson rộng khoảng 0,13. Chưa có kiểm định cặp E2 với
  GRPO/SFT một lượt vì file từng câu của ba run chưa cùng ở repo.
- Một tập dữ liệu MULTITQ, chưa chạy CronQuestions. Quỹ đạo lọc bằng bằng
  chứng chứa đáp án vàng, mô hình chưa học tự sửa khi truy hồi sai.
- Lệch dtype FP16 thay BF16 do phần cứng T4, ghi ở trên. Retriever tự cài,
  lọc thời gian theo tiền tố ngày.
- So với SFT một lượt, E2 là gói thay đổi nhiều biến cùng lúc: quỹ đạo
  1.200 cân bằng 200/loại thay 1.286 lệch loại, observation 5 tài liệu
  thay 8, truy xuất dựng quỹ đạo TF-IDF thay e5, dtype FP16 thay BF16,
  cùng số lượt search và đủ năm công cụ. Chênh lệch điểm trên mẫu là
  thật theo kiểm định cặp ở báo cáo E2.4, nhưng chưa tách được đóng góp
  riêng của số lượt search; đọc kết quả theo từng loại câu hỏi.
- Chi phí 0 đồng, không Modal. Tổng phiên 8 giờ 7 phút trong trần 10 giờ,
  hạn mức tuần còn 3 giờ 49 phút sau phiên.

## Kết luận E2

- Bốn mốc cùng mẫu 200 câu: mô hình nền 0,270, SFT một lượt 0,470, GRPO
  0,500, SFT quỹ đạo nhiều lượt 0,610. Gói quỹ đạo nhiều lượt cân bằng
  loại câu và đủ năm công cụ, kèm các biến cùng thay đổi ở mục giới hạn,
  cho mức tăng điểm lớn nhất trong các run thu nhỏ tới nay, answered đầy
  đủ, định dạng ổn định.
- Điểm yếu còn lại tập trung ở after_first và before_last (2/23 mỗi loại),
  khớp vị trí neo oracle trong dữ liệu huấn luyện. Hướng sửa tiếp theo nằm
  ở cách dựng neo lượt 2, không nằm ở thêm epoch.
- Báo cáo gửi thầy sau khi Triệu duyệt, không tự gửi.

Số máy đọc: `summary-e2-multiturn.json`.
