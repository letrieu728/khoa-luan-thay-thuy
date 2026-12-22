# TKG E2 - Phân tích kết quả 0,610 và bước tiếp theo (20/12/2026)

Số gốc: `summary-e2-multiturn.json`, báo cáo `bao-cao-e2-multiturn-sft.md`.
Run thu nhỏ, không so trực tiếp với 0,855 của bài báo. Không gửi thầy khi
Triệu chưa duyệt.

## Phân tích theo loại câu hỏi

| Loại | n | Tầng A | E2 nhiều lượt | Chênh câu |
|---|---:|---:|---:|---:|
| equal | 63 | 29 (0,4603) | 58 (0,9206) | +29 |
| first_last | 38 | 6 (0,1579) | 32 (0,8421) | +26 |
| before_after | 41 | 14 (0,3415) | 22 (0,5366) | +8 |
| equal_multi | 12 | 4 (0,3333) | 6 (0,5000) | +2 |
| after_first | 23 | 0 (0,0000) | 2 (0,0870) | +2 |
| before_last | 23 | 1 (0,0435) | 2 (0,0870) | +1 |

- Tổng tăng so tầng A: +68 câu. equal và first_last đóng góp 55/68 câu.
- after_first và before_last cộng 4/46 (0,0870), là 42/78 câu sai của E2.
  Trần còn lại nằm chủ yếu ở hai loại này: sửa được một nửa số sai ở đây
  tương đương +21 câu, Hits@1 0,715 trên cùng mẫu, chỉ là phép tính trần,
  không phải dự báo.
- Quỹ đạo huấn luyện đã cân bằng 200/loại nên thiếu mẫu theo loại không
  còn là lời giải thích. Giả thuyết ghi trong báo cáo E2: neo oracle lượt 2
  khi dựng quỹ đạo (859/1.200 quỹ đạo) không khớp neo mô hình tự sinh khi
  đánh giá ở hai loại cần mốc cực trị đầu/cuối.

## Phân bố công cụ khi đánh giá 200 câu

search_time 200, search_specific 77, search_before 50, search_after 44,
search_between 29, answer 200. Mean_search bằng 2,0, tổng 400 hành động
search trên 200 câu, phân bố số lượt từng câu chưa vào repo nên chưa
chứng minh được mọi câu đúng 2 lượt; đủ năm công cụ đã xuất hiện. E2 so
SFT một lượt là gói thay đổi: cân bằng loại câu, observation 5 thay 8
tài liệu, truy xuất dựng quỹ đạo TF-IDF thay e5, FP16 thay BF16, chưa
tách được đóng góp riêng của số lượt search. Mô hình chưa tự quyết định số lượt: ngân sách cố
định 2 lượt học từ quỹ đạo, chưa có bằng chứng lượt thứ ba giúp hay hại.

## Paired win/loss với mốc 0,470 và 0,500

Dữ liệu từng câu của ba run (SFT một lượt, GRPO, E2 nhiều lượt) chỉ còn
trên Kaggle Output, chưa có trong repo, nên chưa tính được win/loss và
McNemar chính xác trong lượt này. Từ hai biên đếm được khoảng p McNemar
hai phía khả thi:

| Cặp | Chênh câu | p khả thi |
|---|---:|---:|
| E2 122 so GRPO 100 | +22 | [4,8e-7; 0,1152] |
| E2 122 so SFT một lượt 94 | +28 | [7,5e-9; 0,0462] |
| GRPO 100 so SFT một lượt 94 | +6 | [0,0312; 0,7197] |

E2 hơn SFT một lượt có ý nghĩa ở mọi cách ghép cặp khả thi (p tối đa
0,0462). E2 hơn GRPO chưa kết luận được nếu không có dữ liệu từng câu.
Notebook chẩn đoán dưới đây gắn cả ba Output và tính cặp chính xác ngay
đầu phiên, trước khi dùng GPU đánh giá.

## Đánh giá các bước E2 tiếp theo trong trần 3 giờ GPU

Hạn mức Kaggle tuần này còn khoảng 3,5 giờ, đặt lại 07:00 26/12. Trần an
toàn phiên tiếp theo: 3 giờ.

| Bước | Ước tính GPU | Vừa trần 3 giờ | Giá trị |
|---|---:|---|---|
| GRPO trên adapter nhiều lượt, 40 bước + đánh giá 200 | khoảng 6,4 giờ theo nhịp GRPO cũ | Không | Cao nhưng chờ đặt lại hạn mức |
| Ablation reward, nhiều cấu hình GRPO | trên 8 giờ | Không | Chờ đặt lại hạn mức |
| Nhúng DE/TNTComplEx reranker + gắn agent + đánh giá | 2-5 giờ, rủi ro cài đặt cao | Biên | Nối luận án cô Anh, làm sau khi rõ nút thắt truy hồi hay suy luận |
| SFT lại quỹ đạo sửa neo | khoảng 8 giờ | Không | Chỉ làm khi chẩn đoán xác nhận giả thuyết neo |
| Chẩn đoán 46 câu khó: ngân sách 3 lượt và bằng chứng oracle | 1,2-1,8 giờ | Có | Phân biệt nút thắt: thiếu lượt tìm, truy hồi không ra bằng chứng, hay suy luận trên bằng chứng đúng vẫn sai |

Bước chọn: chẩn đoán 46 câu after_first và before_last, hai điều kiện
can thiệp trên adapter nhiều lượt có sẵn, không huấn luyện lại.

- Điều kiện ngân sách 3 lượt: trả lời trước 3 lượt tìm bị chặn bằng
  observation yêu cầu tìm thêm với neo thời gian khác. Đo hits, answered,
  mean_search, phân bố công cụ trên 46 câu, đối chiếu gốc 4/46.
- Điều kiện bằng chứng oracle: observation lượt 2 thay bằng tài liệu
  corpus chứa đáp án vàng. Đây là chẩn đoán trần truy hồi, nhãn oracle,
  không so điểm với các mốc. Oracle cao mà ngân sách 3 thấp: nút thắt ở
  truy hồi/neo, hướng sửa là dựng lại quỹ đạo neo tự sinh hoặc reranker.
  Oracle vẫn thấp: nút thắt ở suy luận mốc cực trị, hướng sửa là quỹ đạo
  dạy chọn đầu/cuối tường minh.
- Đầu phiên tính paired win/loss và Hits@1 theo loại cho ba mốc từ ba
  file raw gắn Input, không tốn GPU.

## Notebook đã chuẩn bị

`../kaggle-tkg-e24-hard-diag.ipynb`, 11 cell, cú pháp đạt. Gắn Input:
Output `tkg-multiturn-sft` (adapter nhiều lượt, `eval200_multiturn_raw.jsonl`),
Output `tkg-tier-b-diagnostic` (`eval200_raw.jsonl`), Output
`tkg-tier-b-grpo` (`eval200_grpo_raw.jsonl`), Secret `WANDB_API_KEY`,
GPU T4 x2, Internet on. Nạp adapter FP16 4-bit, `model.eval()`, harness
đã sửa, lưu raw từng điều kiện, tracking W&B run `TKG-E2.4-hard-diag`:
hits/answered tích lũy từng điều kiện.

Ước tính phiên: cài đặt và index e5 0,4-0,6 giờ, nạp mô hình 0,1 giờ,
khói thử 4 câu 0,1 giờ, hai điều kiện 46 câu khoảng 0,6-0,9 giờ theo nhịp
đánh giá E2 (76,34 phút/200 câu). Tổng 1,2-1,8 giờ, trong trần 3 giờ.
Cổng dừng: khói thử ngân sách 3 answered dưới 3/4 thì dừng, đọc raw, không
chạy hai điều kiện. Vượt 2,5 giờ chưa xong điều kiện thứ nhất thì dừng,
giữ kết quả điều kiện đã xong.

Chưa chạy GPU trong lượt chuẩn bị này. Sau đặt lại hạn mức 26/12: GRPO
trên adapter nhiều lượt hoặc SFT quỹ đạo sửa neo, chọn theo kết quả chẩn
đoán. Chi phí 0 đồng, không Modal.
