# TKG-Thinker tầng B - kết quả SFT và cổng G-B3 (19/12/2026)

Run thu nhỏ, không so trực tiếp với 0,855 của bài báo. Lệch cấu hình ghi ở
`ke-hoach-tang-b.md` mục 5. Không gửi thầy khi Triệu chưa duyệt.

## Quy trình đã chạy

- Kaggle `letrieuzzzz/tkg-tier-b` Version 2, GPU T4 x2, bắt đầu
  19/12/2026 14:20:57 +07, chạy 21.147,2 giây (5 giờ 52 phút 27 giây),
  kết thúc khoảng 20:13 +07 với trạng thái Failed ở cell GRPO (xem dưới).
  Output 4,25 GB. Version 1 trước đó fail sau 6 phút 30 giây
  (401 khi tải `train.json`), đã sửa và chạy lại thành Version 2.
- W&B `24022750-vietnamnet/tkg-thinker`, run `8farxcfi`
  (TKG-B-SFT-QLoRA), Finished, runtime 5 giờ 45 phút 48 giây.
- Quỹ đạo SFT tự dựng từ MULTITQ train: 1.286 sau lọc (mục tiêu 2.000,
  qua cổng G-B1 tối thiểu 1.200): equal 400, first_last 350,
  before_after 289, equal_multi 106, before_last 73, after_first 68.
- SFT QLoRA r=16, alpha=32, 2 epoch, 321 bước tối ưu, lr 1e-4 cosine,
  grad_accum 8, max_len 4096, trainable 40.370.176 tham số (0,5273%).
  Thời gian huấn luyện 315,58 phút. Loss bước 1 là 1,81278, bước cuối
  321 là 0,010862, grad_norm cuối 0,073842, lr cuối 2,52e-09.
- Đánh giá đúng mẫu 200 câu tầng A (seed 42, phân tầng theo qtype),
  16,96 phút.

## Số cuối và cổng G-B3

| Chỉ số | SFT tầng B | Tầng A (mô hình nền) | Cổng G-B3 |
| --- | ---: | ---: | ---: |
| Hits@1 | 0,000 (0/200) | 0,270 (54/200) | tối thiểu 0,35 |
| EM | 0,000 (0/200) | 0,220 (44/200) | - |
| answered | 0/200 | 128/200 | tối thiểu 150/200 |
| mean_search | 0,0 | 2,385 | - |

Cổng G-B3 không đạt cả hai điều kiện. GRPO không chạy, đúng quy trình
kế hoạch mục 4: không chạy GRPO, giữ kết quả SFT, chuyển dự phòng.
Không có khóa GRPO/reward nào trong W&B summary của run.

Notebook fail sau eval tại assert `STAGE == "grpo"` ở cell GRPO
(STAGE của phiên là "sft"), nên cell đóng gói `tier-b-results.tar.gz`
không chạy. Adapter SFT, adapter epoch 1/2, `summary-sft.json`,
`results-sft.jsonl`, `sft_trajectories.jsonl` vẫn còn trong Kaggle
Output của Version 2. Notebook trong repo đã sửa: cell GRPO bỏ qua khi
STAGE khác "grpo" để cell đóng gói luôn chạy, đọc đúng
`summary-sft.json`, eval gọi `model.eval()` và lưu raw generation
từng câu.

## Điểm chưa xác định được từ số hiện có

`answered = 0` và `mean_search = 0` trên cả 200 câu nghĩa là không câu
nào sinh ra thẻ `<answer>` hay thẻ search đóng đúng định dạng mà parser
bắt được, trong khi loss SFT cuối 0,010862 trên chính định dạng quỹ đạo
đó. File kết quả của phiên này không lưu raw generation, nên chưa phân
biệt được ba khả năng: mô hình sụp định dạng khi sinh tự do, lỗi phía
harness sinh/parse, hay tổ hợp cả hai. Khác biệt harness eval tầng B so
với tầng A đã rà soát trong code: không gọi `model.eval()` sau huấn
luyện (dropout LoRA 0,05 còn bật), `max_new_tokens` 256 thay vì 512,
action không hợp lệ thì kết thúc câu ngay thay vì chèn observation sửa
lỗi như harness tầng A, sinh theo lô 8 câu left-padding thay vì từng
câu, compute FP16 thay vì BF16. Cổng khói thử định dạng G-B2 (20 câu
đầu, answer đúng định dạng tối thiểu 16/20, sửa định dạng một lần)
chưa được cài trong notebook nên không kích hoạt trước eval 200 câu.

Vì vậy số 0/200 là số thật của phiên chạy này và cổng G-B3 trượt là
kết luận đúng quy trình, nhưng chưa đủ căn cứ ghi "SFT làm mô hình mất
khả năng trả lời" trong báo cáo Bài 2 khi chưa có raw generation.

## Bước tiếp theo theo kế hoạch

1. Chẩn đoán định dạng theo G-B2 từ adapter SFT đã có trong Kaggle
   Output, không huấn luyện lại: chạy khói thử 20 câu, lưu raw
   generation, kiểm tra thẻ answer/search. Sửa định dạng một lần nếu
   lỗi nằm ở harness; vẫn không đạt thì ghi báo cáo chẩn đoán.
2. Dự phòng đào sâu tầng A (kế hoạch mục 7) kích hoạt do G-B3 không
   đạt: thêm 200 câu CronQuestions phân tầng, mô hình nền 4-bit NF4,
   retriever và harness như tầng A, phân tích lỗi theo qtype hai tập.
   Dự kiến 3-5 giờ gồm dựng corpus CronQuestions và kiểm chứng định
   dạng trước khi chạy.
3. Tổng giờ GPU tầng B đã dùng khoảng 6 giờ phiên Kaggle, dưới trần
   20 giờ. Chi phí 0 đồng, không Modal.

## File kèm

- `summary-sft.json`: nội dung đọc nguyên văn từ Kaggle Output
  Version 2. `results-sft.jsonl`: 200 dòng đọc nguyên văn xác nhận
  mọi dòng `pred` null, `n_search` 0; file trong repo tái dựng từ
  cùng mẫu 200 câu tầng A theo đúng thứ tự, kích thước 23.833 byte
  khớp file gốc trên Kaggle.
- Ảnh panel W&B thật của run `8farxcfi` trong `../hinh-anh/`
  (PNG tải từ panel, đã thu nhỏ bề ngang để đẩy GitHub).
- Adapter SFT (161,53 MB) giữ ở Kaggle Output, không đẩy GitHub.
