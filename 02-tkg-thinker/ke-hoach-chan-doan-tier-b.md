# Chẩn đoán lỗi đánh giá TKG tầng B và sửa harness (19/12/2026)

Trạng thái: đã chạy Kaggle 19-20/12/2026, khói thử 20/20 answered, đánh giá
200 câu Hits@1 0,470, answered 200/200, qua cổng GRPO. Báo cáo kết quả:
`ket-qua-tier-b/bao-cao-chan-doan-sft.md`.
Notebook: `kaggle-tkg-tier-b-diagnostic.ipynb`. Không huấn luyện lại.
Adapter: Output notebook `tkg-tier-b` Version 2, thư mục `adapter-sft`.

## Số đã đo

- SFT QLoRA: 1.286 quỹ đạo, 321 bước, 315,58 phút, loss cuối 0,010862.
- Đánh giá Version 2: 200/200 câu, Hits@1 0, EM 0, answered 0,
  mean_search 0,0, thời gian 16,96 phút.
- Thời gian đánh giá 16,96 phút cho 25 lô 8 câu cho thấy mô hình sinh
  chuỗi dài, không dừng ngay ở token kết thúc. Đầu ra thô không được lưu
  nên chưa kết luận được mô hình sụp định dạng hay harness hỏng.

## Nguyên nhân khả thi, xếp theo mức ưu tiên kiểm chứng

1. **Harness sinh khác tầng A ở bốn điểm cùng lúc.** Eval Version 2 không
   gọi `model.eval()` sau huấn luyện nên LoRA dropout 0,05 còn bật;
   compute FP16 thay BF16 của tầng A; sinh lô 8 câu left-padding thay vì
   từng câu; không có tiêu chí dừng ở thẻ đóng action. Tổ hợp này đủ làm
   đầu ra lệch định dạng trên toàn bộ 200 câu.
2. **`max_new_tokens` 256 và không dừng ở `</search_time>`.** Quỹ đạo
   huấn luyện là một lượt assistant trọn vẹn gồm think, plan, search,
   observation 8 tài liệu, think, answer, độ dài trung bình 1.422 token.
   Sinh tự do không dừng sẽ đi tiếp vào observation tự bịa sau thẻ search;
   parser Version 2 lấy thẻ search cuối cùng và kết thúc câu khi không
   bắt được thẻ nào, không chèn observation sửa lỗi như tầng A.
3. **Quỹ đạo huấn luyện hẹp và lệch instruction.** Mẫu cố định think,
   plan, `search_time` bằng nguyên câu hỏi, observation dạng `[i]`,
   think chứa sẵn đáp án, answer. Thiếu think thứ hai trước search theo
   instruction, không có các hàm search theo thời gian, không có lượt
   sửa lỗi. Loss 0,010862 sau 2 epoch cho thấy khớp mẫu huấn luyện rất
   chặt; khả năng tổng quát hoá định dạng chưa được đo.
4. **Prompt user không có tiền tố `Question: `** như tầng A. Huấn luyện
   và đánh giá tầng B nhất quán với nhau nên đây không phải nguyên nhân
   trực tiếp của 0/200, nhưng làm số tầng B không so cặp thuần với tầng A.
5. **Parser chặt.** Regex đòi đúng ngoặc và dấu nháy, không kiểm tra
   định dạng thời gian, action sai là dừng câu. Tầng A dùng
   `ast.literal_eval`, kiểm tra thời gian, chèn observation sửa lỗi và
   tiếp tục tối đa 8 lượt.
6. **Cắt chuỗi huấn luyện ở 4.096 token phía phải** có thể cắt mất
   answer ở quỹ đạo dài. Độ dài trung bình 1.422 token, chưa có phân
   phối độ dài nên chưa lượng hoá được; không giải thích được 0/200
   trên toàn bộ mẫu.

Che loss đã rà soát: prompt và observation bị che, token assistant còn
lại tính loss, token `<|im_end|>` cuối chuỗi nằm trong nhãn. Không thấy
lỗi che loss làm mất tín hiệu học định dạng.

## Sửa trong notebook chẩn đoán

- Nạp adapter từ Input, tìm tự động `adapter_config.json`, ưu tiên
  `adapter-sft`, không huấn luyện lại.
- `model.eval()`, tắt train-mode và LoRA dropout khi sinh.
- Compute BF16 khớp tầng A, mô hình nền 4-bit NF4.
- Khói thử 20 câu đầu mẫu 200, sinh từng câu batch 1, loại biến left-pad.
- `max_new_tokens` 512, tiêu chí dừng khi xuất hiện thẻ đóng search
  hoặc answer; cắt chuỗi tại thẻ đóng đầu tiên, bỏ observation tự bịa.
- Parser dùng `ast.literal_eval`, kiểm tra định dạng thời gian, action
  sai chèn observation sửa lỗi và tiếp tục, tối đa 8 lượt.
- Observation khớp quỹ đạo huấn luyện: `[i] contents`, 8 tài liệu đầu
  trong top-15 truy hồi.
- Lưu đầu ra thô từng lượt vào `smoke20_raw.jsonl`, gồm raw, chuỗi sau
  cắt, action, tham số, observation. Đánh giá 200 câu lưu
  `eval200_raw.jsonl` cùng định dạng.
- Tracking W&B dự án `tkg-thinker`, run `TKG-B-diagnostic-eval`:
  Hits@1, EM, answered của khói thử và tích lũy khi đánh giá 200 câu.

## Cổng và quy trình chạy

1. Gắn Output `tkg-tier-b` Version 2 làm Input, gắn Secret
   `WANDB_API_KEY`, GPU T4 x2, Internet bật, Save & Run All.
2. Khói thử 20 câu: cổng answer đúng định dạng tối thiểu 16/20.
3. Đạt cổng: đánh giá tiếp đúng 200 câu tầng A, lô 4 câu, báo Hits@1,
   EM, answered, mean_search, cổng GRPO Hits@1 tối thiểu 0,35 và
   answered tối thiểu 150/200.
4. Không đạt cổng: dừng, không đánh giá 200 câu, không huấn luyện lại.
   Kết luận từ `smoke20_raw.jsonl` theo nhóm: đầu ra rỗng, lặp vô hạn,
   sai tên thẻ, sai ngoặc tham số, search đúng nhưng không answer.
5. Đóng gói `tier-b-diag-results.tar.gz` trong cả hai trường hợp.

## Giới hạn

- Chẩn đoán sửa bốn biến harness cùng lúc để khôi phục đánh giá, không
  tách được đóng góp riêng của từng biến. Muốn tách biến cần chạy thêm
  các lượt khói thử 20 câu bật tắt từng sửa, chỉ làm nếu kết quả khói
  thử đầu tiên đạt cổng.
- Retriever trong notebook chẩn đoán tự cài bằng e5 và tích vô hướng
  trên GPU, lọc thời gian theo tiền tố ngày, thay server FAISS của
  tầng A. Thứ hạng truy hồi có thể lệch nhỏ so với tầng A.
- Số đánh giá lại, nếu có, ghi nhãn "SFT đánh giá lại harness sửa",
  không thay số 0/200 của Version 2 trong lịch sử chạy.
