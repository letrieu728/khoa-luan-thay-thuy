# Nháp báo cáo giữa kỳ thử nghiệm - soạn 10/12/2026, chưa gửi thầy

Trạng thái 19/12/2026: nháp cũ 10/12, số PersonalAI đã có ở `01-personalai-2.0/bao-cao-bai-1-personalai-2.0.md`.

Trạng thái: bản nháp sạch để Triệu duyệt (cổng G2) trước tối 11/12/2026.
Mọi số dưới đây lấy từ bằng chứng đã xác minh; phần PersonalAI chưa có
số thì ghi thẳng là chưa có, không điền số dự đoán. Lịch 5 tuần là lịch
em tự đặt, thầy chưa cho hạn chót - câu này giữ trong bản gửi để thầy
biết đây là báo cáo theo cam kết "thử xong em báo cáo lại".

---

Kính gửi thầy,

Em báo cáo giữa kỳ phần thử nghiệm thầy giao, theo lịch em tự đặt
(Tuần 2 kết thúc 11/12). Em thử hai bài PersonalAI 2.0 và TKG-Thinker
trên công nghệ miễn phí, chi phí 0 đồng. Em chỉ gọi là tái hiện khi
chạy đúng phương pháp của bài trên dữ liệu của bài; phần đánh giá mô
hình nền em ghi rõ là harness của em, không phải kết quả của bài báo.

## 1. TKG-Thinker - tầng đánh giá mô hình nền đã xong

- Cấu hình: Qwen2.5-7B-Instruct chưa huấn luyện, lượng tử hóa 4-bit
  NF4, đánh giá trên 200 câu MULTITQ phân tầng bằng harness em tự viết.
  Số này không so trực tiếp với 0,855 của bài báo, vì bài báo đã huấn
  luyện SFT + GRPO.
- Kết quả: Hits@1 0,2700 (54/200), EM-style 0,2200 (44/200). Trả lời
  được 128 câu, 72 câu không trả lời, trung bình 2,385 lần gọi tìm
  kiếm mỗi câu. Em đã tính lại độc lập từ file kết quả 200 bản ghi,
  khớp tuyệt đối.
- Điểm yếu rõ nhất là câu hỏi thứ tự thời gian: after_first 0/23,
  before_last 1/23, trong khi equal đạt 0,4603 (29/63) và
  before_after đạt 0,3415 (14/41). Theo đáp án, câu hỏi thực thể đạt
  0,3262 (46/141), câu hỏi thời gian chỉ 0,1356 (8/59).
- Phần này xong sớm hơn lịch em tự đặt khoảng một tuần.

## 2. PersonalAI 2.0 - chưa có số, em ghi rõ chỗ kẹt

- Pha khói thử P1 (20 tài liệu, 20 câu) chưa cho số Memorize/QA. Lượt
  chạy trên Kaggle xếp hàng từ tối 29/11 và em chưa đọc được trạng
  thái của lượt chạy đó, nên em không khẳng định lượt chạy hỏng hay
  đã xong. Dữ liệu HotpotQA cho pha tiếp theo đã chuẩn bị xong từ
  22/11, phần kẹt nằm ở pipeline chạy, không phải dữ liệu.
- Vì vậy hai pha sau (tái hiện mini 100 câu HotpotQA và ablation tắt
  plan enhancement) chưa chạy được trong Tuần 2. Em sẽ báo bổ sung
  ngay khi có số thật, kèm phân tích lỗi, thay vì điền số ước lượng.

## 3. Luận án của cô Anh

Em đã đọc toàn văn luận án về hoàn thiện đồ thị tri thức. Một số bảng
số trong luận án có điểm chưa nhất quán giữa các chỉ số, nên em chưa
trích các bảng đó; em chỉ nêu nhận định định tính kèm số bảng, và xin
thầy cho em biết nên hỏi lại cô Anh trước khi trích hay trích kèm ghi
chú cảnh báo.

## 4. Phần chưa làm và bước tiếp theo

- PersonalAI: đọc trạng thái lượt chạy P1, sửa và chạy lại nếu hỏng,
  rồi mới sang 100 câu HotpotQA và ablation.
- TKG-Thinker: quyết định có làm tầng huấn luyện SFT + GRPO thu nhỏ
  trong trần giờ GPU miễn phí hay đào sâu thêm phần đánh giá.
- Báo cáo cuối dự kiến 24-25/12 sẽ gồm đủ hai bài và đề xuất hướng
  khóa luận để thầy quyết định.

## 5. Câu em xin ý kiến thầy

1. Mô hình nền yếu nhất ở câu hỏi thứ tự thời gian - em nên đào sâu
   thêm phần đánh giá hay ưu tiên tầng huấn luyện thu nhỏ?
2. Nếu cấu hình tối thiểu trên Kaggle không đạt độ trễ như bài báo,
   thầy muốn em giữ đúng cấu hình bài báo hay chấp nhận mô hình nhỏ
   hơn và ghi rõ độ lệch?
3. Các bảng số luận án chưa nhất quán - em nên chờ hỏi lại cô Anh
   trước khi trích không ạ?

Em cảm ơn thầy đã giao hai bài này để em thử. Nếu kết quả trên đạt yêu
cầu của thầy, em xin phép được gặp thầy trực tiếp một buổi ngắn để
thầy xem xét việc hướng dẫn khóa luận cho em; nếu chưa đạt, thầy cứ
chỉ cho em phần cần làm lại, em sẽ báo cáo lại sau khi sửa.

Em Lê Quốc Triệu, K69 HTTT.

---
