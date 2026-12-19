# TKG-Thinker tầng B - chẩn đoán harness và đánh giá lại SFT (19-20/12/2026)

Run thu nhỏ, không so trực tiếp với 0,855 của bài báo. Lệch cấu hình ghi ở
`../ke-hoach-tang-b.md` mục 5. Không gửi thầy khi Triệu chưa duyệt.

## Quy trình đã chạy

- Kaggle `letrieuzzzz/tkg-tier-b-diagnostic` Version 1, private, GPU T4 x2,
  Internet bật, Save & Run All thành công, thời gian phiên 2 giờ 19 phút
  55 giây.
- Adapter nạp từ Output notebook `tkg-tier-b` Version 2, thư mục
  `tier-b/adapter-sft`. Không huấn luyện lại.
- W&B `24022750-vietnamnet/tkg-thinker`, run `psce8kco`
  (TKG-B-diagnostic-eval), log Hits@1, EM, answered tích lũy trong lúc chạy.
- Đầu ra thô từng lượt lưu trong Kaggle Output: `tier-b-diag/smoke20_raw.jsonl`,
  `tier-b-diag/eval200_raw.jsonl`, `summary-smoke20.json`,
  `summary-eval200.json`, tarball `tier-b-diag-results.tar.gz` 51,54 kB.

## Harness đã sửa so với lượt đánh giá Version 2

Lượt Version 2 cho Hits@1 0, answered 0/200, mean_search 0,0. Notebook chẩn
đoán sửa các điểm sau, chi tiết ở `../ke-hoach-chan-doan-tier-b.md`:

- `model.eval()` trước khi sinh, tắt LoRA dropout 0,05 còn bật sau huấn luyện.
- Compute BF16 khớp tầng A, thay FP16 của lượt Version 2. Mô hình nền 4-bit NF4.
- Khói thử sinh từng câu batch 1; đánh giá 200 câu lô 4 thay lô 8 left-padding.
- `max_new_tokens` 512 thay 256, dừng ở thẻ đóng search/answer đầu tiên, cắt
  bỏ observation mô hình tự bịa sau thẻ đóng.
- Parser `ast.literal_eval`, kiểm tra định dạng thời gian, action sai chèn
  observation sửa lỗi và tiếp tục tối đa 8 lượt, thay vì dừng câu.
- Observation khớp quỹ đạo huấn luyện: `[i] contents`, 8 tài liệu đầu trong
  top-15 truy hồi e5.

Sửa nhiều biến cùng lúc nên không tách được đóng góp riêng của từng biến.
Kết luận được phép rút ra: lỗi 0/200 nằm ở harness sinh/parse của lượt
Version 2, không phải mô hình mất khả năng trả lời sau SFT.

## Số đo

Khói thử 20 câu đầu mẫu 200, batch 1, 10,43 phút: answered 20/20, cổng
answer đúng định dạng tối thiểu 16/20 đạt, Hits@1 8/20 = 0,400, EM 8/20,
hành động đầu tiên `search_time` 20/20, đầu ra rỗng 0, mean_search 1,0,
mean_invalid 0,0.

Đánh giá đúng mẫu 200 câu tầng A (seed 42, phân tầng theo qtype), lô 4 câu,
121,14 phút:

| Chỉ số | SFT harness sửa | SFT Version 2 | Tầng A mô hình nền | Cổng G-B3 |
| --- | ---: | ---: | ---: | ---: |
| Hits@1 | 0,470 (94/200) | 0,000 (0/200) | 0,270 (54/200) | tối thiểu 0,35 |
| EM | 0,470 (94/200) | 0,000 (0/200) | 0,220 (44/200) | - |
| answered | 200/200 | 0/200 | 128/200 | tối thiểu 150/200 |
| mean_search | 1,0 | 0,0 | 2,385 | - |
| mean_invalid | 0,0 | chưa đo | chưa ghi | - |

Cổng G-B3 đạt cả hai điều kiện: Hits@1 0,470 trên mức 0,35, answered
200/200 trên mức 150/200. GRPO được mở theo kế hoạch mục 4. Số 0/200 của
Version 2 giữ nguyên trong lịch sử chạy, số 0,470 ghi nhãn "SFT đánh giá
lại harness sửa".

## Giới hạn đọc số

- mean_search 1,0 khác hẳn tầng A 2,385: adapter SFT luôn gọi đúng một lượt
  `search_time` rồi trả lời, đúng mẫu quỹ đạo huấn luyện một lượt search.
  Các hàm search theo thời gian `search_specific`, `search_before`,
  `search_after`, `search_between` không xuất hiện ở hành động đầu tiên của
  khói thử. Đây là giới hạn quỹ đạo hẹp tự dựng, không phải hành vi của bài
  báo với quỹ đạo teacher GPT-4o nhiều lượt.
- Hits@1 bằng EM (94/200 cả hai): đáp án sinh ra hoặc khớp nguyên văn đáp án
  vàng, hoặc sai hẳn, không có đáp án dài chứa đáp án vàng như mô hình nền.
- Retriever notebook chẩn đoán tự cài e5 tích vô hướng trên GPU, lọc thời
  gian theo tiền tố ngày, thay server FAISS tầng A. Thứ hạng truy hồi có thể
  lệch nhỏ so với tầng A nên so sánh cặp với tầng A không thuần một biến.
- Prompt user không có tiền tố `Question: ` như tầng A, nhất quán giữa huấn
  luyện và đánh giá tầng B.
- Mẫu 200 câu, chưa có khoảng tin cậy trong báo cáo này. Bảng ba mốc tầng A,
  SFT, GRPO kèm khoảng tin cậy Wilson lập sau khi có số GRPO.

## Bước tiếp theo

GRPO thu nhỏ theo kế hoạch: nạp adapter-sft, harness đã sửa, 40 bước,
160 prompt tập train không trùng ứng viên SFT, nhóm 4 rollout, reward theo
công thức 5-8 của bài báo, tracking W&B reward, Hits@1, RAM/VRAM. Sau GRPO
đánh giá lại đúng 200 câu, so với mốc SFT 0,470, kém hơn thì quay lui
adapter SFT. Notebook: `../kaggle-tkg-tier-b-grpo.ipynb`, kế hoạch
`../ke-hoach-grpo-tier-b.md`. Tổng giờ GPU tầng B đã dùng khoảng 8,5 giờ,
dưới trần 20 giờ. Chi phí 0 đồng, không Modal.
