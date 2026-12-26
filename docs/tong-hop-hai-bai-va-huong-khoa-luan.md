# Tổng hợp hai bài báo, luận án nền và đề xuất hướng khóa luận

Ngày lập: 20/12/2026. Trạng thái: Bài 1 PersonalAI 2.0 và Bài 2
TKG-Thinker hoàn thành ở phạm vi thu nhỏ đã ghi, luận án của cô Anh đã đọc
toàn văn. Chưa gửi thầy.

## 1. Ba tài liệu trong một pipeline

| Khâu | Tài liệu | Việc đã làm | Số chính của lượt chạy này |
| --- | --- | --- | --- |
| Xây dựng đồ thị từ tài liệu, truy hồi, trả lời | PersonalAI 2.0, arXiv:2605.13481 v5, preprint | P1 khói thử, P2/P3a/P3b ablation 100 câu HotpotQA, pool 200 tài liệu vàng | Điểm chấm tay câu bất đồng P2 59/100, P3a 56/100, P3b 57/100, khoảng tin cậy chồng lấp, 24-27/100 câu không sinh đáp án nội dung |
| Hoàn thiện đồ thị tri thức | Luận án Tiến sĩ của TS. Nguyễn Thị Thùy Anh, ĐHQGHN-UET 2025 | Đọc toàn văn, kiểm chứng số liệu, chưa chạy thử nghiệm theo luận án | Ba hướng: học chuyển giao Ch.2, đa phương thức Ch.3, nhúng lịch đại DE-RotatE-sinc Ch.4. Một số bảng chưa nhất quán nội bộ, chưa trích số các bảng đó |
| Khai thác đồ thị thời gian bằng agent | TKG-Thinker, EMNLP 2026 | Tầng A mô hình nền, tầng B SFT QLoRA + GRPO thu nhỏ, cùng mẫu 200 câu MULTITQ | Hits@1 mô hình nền 0,270, SFT 0,470, GRPO 0,500, answered 128/200 lên 200/200 |

Pipeline nối ba khâu: xây dựng đồ thị từ tài liệu, hoàn thiện phần thiếu
và nhiễu của đồ thị đã xây, khai thác đồ thị đã hoàn thiện để trả lời câu
hỏi, gồm câu hỏi nhạy thời gian. Hai lượt chạy thu nhỏ cho số ở khâu xây
dựng-truy hồi và khâu khai thác. Khâu hoàn thiện hiện là nền lý thuyết và
nguồn đề xuất, chưa có số chạy riêng.

Báo cáo từng bài: `../01-personalai-2.0/bao-cao-bai-1-personalai-2.0.md`,
`../02-tkg-thinker/bao-cao-bai-2-tkg-thinker.md`. Tóm tắt và kiểm chứng ba
tài liệu: `tom-tat-va-ke-hoach-3-tai-lieu.md`, `kiem-chung/`.

## 2. Kết quả hai bài đặt cạnh nhau

### 2.1 PersonalAI 2.0

- Pipeline chạy thật trên Kaggle miễn phí, stack 6 service dựng tay,
  Qwen2.5 7B, embedding multilingual-e5-large, siêu tham số theo bài báo
  (max_paths 18, filter max_k 50, clue-query tối đa 8, tiền xử lý tắt).
- P1: Memorize 20/20 tài liệu, 2,319 tài liệu/phút, EM 2/20, độ trễ
  trung bình 16,1 giây/câu. Cấu hình weak + BFS chỉ kiểm chứng đường ống.
- P2/P3a/P3b, 100 câu, pool 200 tài liệu vàng, đồ thị dựng lại mỗi lượt:
  contains_gold 52/47/49, judge thô 61/57/59, điểm chấm tay toàn bộ
  67 câu bất đồng judge-contains_gold là 59/56/57 (thang riêng, khác
  judge hiệu chỉnh ép `None` thành sai 52/53/55), độ trễ trung bình
  34,9/42,5/36,0 giây/câu. Thứ tự ba cấu hình theo điểm chấm tay không
  đổi so với judge thô, khoảng Wilson 95% chồng lấp rộng.
- Không đo được đóng góp dương của plan enhancement trên tập con này:
  tắt plan, điểm chấm tay câu bất đồng 59 xuống 56, contains_gold 52 xuống 47,
  độ trễ tăng 7,6 giây/câu, `<|NotEnoughtInfo|>` tăng 12 lên 16. Bài báo
  Bảng VI HotpotQA 100 câu: BS+NR plan bật 0,75, plan tắt 0,58,
  BS+WC plan bật 0,73, chỉ tham chiếu quy mô vì chưa xác minh trùng tập
  100 câu, đồ thị bài báo 3.933 tài liệu dựng 35 giờ, judge bài báo có
  kiểm chứng người alpha 0,93, judge lượt này tự chấm chưa kiểm chứng
  người.
- Giới hạn lớn nhất: 24-27/100 câu không sinh đáp án nội dung ở mọi cấu
  hình (`None` 9-12, `<|NotEnoughtInfo|>` 12-16). 30/100 câu sai ở cả ba
  cấu hình, 36/100 đúng ở cả ba. Baseline truy hồi TF-IDF cùng pool:
  recall@5 0,975, both@2 0,83, chỉ đo truy hồi tài liệu, không sinh đáp
  án. Bằng chứng cần truy hồi phần lớn có trong pool, lỗi nằm nhiều ở
  dựng đồ thị, duyệt, tổng hợp và thang chấm, chưa tách được tỉ lệ từng
  khâu vì trace đầy đủ từng bước chưa có.

### 2.2 TKG-Thinker

- Tầng A mô hình nền: Hits@1 0,270 (54/200), EM 0,220 (44/200),
  answered 128/200, mean_search 2,385. Yếu nhất ở câu thứ tự thời gian:
  after_first 0/23, before_last 1/23, equal 0,4603 (29/63). Đáp án
  entity 0,3262 (46/141), đáp án time 0,1356 (8/59).
- SFT QLoRA 1.286 quỹ đạo tự dựng: loss cuối 0,010862. Đánh giá lượt đầu
  answered 0/200 do lỗi harness sinh/parse, chẩn đoán sửa harness đánh
  giá lại cùng adapter Hits@1 0,470 (94/200), answered 200/200.
- GRPO thu nhỏ 40 bước, reward công thức 5-8: reward trung bình 10 bước
  đầu 0,573, 10 bước cuối 0,632, đánh giá lại Hits@1 0,500 (100/200),
  answered 200/200. Hơn SFT +6 câu, khoảng Wilson 95% SFT
  [0,4020; 0,5391], GRPO [0,4314; 0,5686], chưa kết luận ý nghĩa thống
  kê trên mẫu 200 câu.
- Bài báo Bảng 1: Qwen2.5-7B SFT+GRPO Hits@1 0,855 trên toàn bộ test
  MULTITQ. Run thu nhỏ lệch ở quỹ đạo tự dựng một lượt `search_time`
  thay quỹ đạo teacher GPT-4o nhiều lượt, QLoRA thay full fine-tuning,
  GRPO 160 prompt/40 bước thay batch 256/80 bước qua veRL trên
  8x A800, mẫu 200 câu thay 54.584 câu. Mean_search 1,0 ở cả SFT và
  GRPO là dấu vết trực tiếp của quỹ đạo hẹp.

### 2.3 Điểm chung rút ra từ số đo

- Cả hai hệ đều bị giới hạn bởi khâu trung gian, không phải chỉ mô hình
  sinh đáp án. PersonalAI: bằng chứng có trong pool nhưng 24-27% câu
  không ra đáp án nội dung. TKG-Thinker mô hình nền: 72/200 câu không
  answered, câu thứ tự thời gian gần như 0. Huấn luyện định dạng hành
  động ở TKG-Thinker sửa được answered và tăng +40 câu ở giai đoạn SFT.
- Thang chấm và harness quyết định kết luận ở quy mô nhỏ. Judge tự chấm
  PersonalAI có 23 dương tính giả và 18 âm tính giả trong 67 câu bất
  đồng. Harness TKG-Thinker sai cho 0/200, sửa harness cho 0,470 trên
  cùng adapter. Mọi so sánh ở quy mô này cần dữ liệu từng câu, đầu ra
  thô và khoảng tin cậy kèm theo.
- Chi phí là ràng buộc thiết kế thật. PersonalAI bài báo: đồ thị
  HotpotQA dựng 35 giờ, độ trễ 115 giây/câu ở quy mô đầy đủ.
  TKG-Thinker bài báo: 8x A800, quỹ đạo teacher GPT-4o. Cả hai lượt chạy
  thu nhỏ giữ chi phí 0 đồng, không Modal, tổng giờ GPU tầng B
  khoảng 15,0/20 giờ trần.

## 3. Luận án của cô Anh trong pipeline

Luận án "Nghiên cứu phát triển các kỹ thuật học máy hoàn thiện đồ thị tri
thức", ngành Hệ thống thông tin, người hướng dẫn PGS.TS Hà Quang Thụy và
PGS.TS Phan Xuân Hiếu. Ba đóng góp theo chương:

- Ch.2 học chuyển giao: BERT/FastText-GRU-KGC, huấn luyện trước bộ mã hóa
  tên văn bản trên đồ thị mở lớn, chuyển giao sang đồ thị đích nhỏ không
  cần đối sánh thực thể. Liên hệ trực tiếp với đồ thị PersonalAI xây từ
  tài liệu: thực thể mới, tên diễn đạt khác nhau, chống trùng lặp exact
  match tạo subgraph rời nhau.
- Ch.3 đa phương thức: ViT-AdaMF-MAT và T5-ViT-AdaMF-MAT, trọng số thích
  ứng theo phương thức cấu trúc/ảnh/văn bản. Kết luận của tác giả: không
  mô hình nào tốt trên mọi tập dữ liệu, chọn theo độ dài văn bản và tỉ
  lệ có ảnh.
- Ch.4 thời gian: DE-RotatE và DE-RotatE-sinc, nhúng lịch đại với hàm
  sinc cho dữ kiện chỉ đúng trong khoảng hữu hạn, thực nghiệm ICEWS14,
  ICEWS05-15, GDELT. Cùng dạng bộ bốn (h, r, t, thời gian) và họ dữ liệu
  sự kiện với TKG-Thinker. Luận án điền chỗ thiếu bằng nhúng, TKG-Thinker
  suy luận dạng agent trên đồ thị đã có.

Hạn chế tác giả tự nêu: mỗi chương cải tiến thành phần, một số kết quả
chưa đạt kỳ vọng, phân tích lỗi chưa kỹ. Hướng tiếp theo của tác giả gồm
tích hợp hoàn thiện đồ thị vào chatbot và phân tích lỗi. Hai điểm này nối
trực tiếp với số đo hai bài: lỗi không sinh đáp án của PersonalAI và lỗi
thứ tự thời gian của TKG-Thinker đều chưa tách được phần do đồ thị thiếu
và phần do suy luận.

Cảnh báo số liệu giữ nguyên: một số bảng luận án có điểm chưa nhất quán
giữa các chỉ số, gồm quan hệ MR-MRR ở Bảng 2.6/2.7 và khác biệt Bảng 4.7
so với 4.8 cho cùng cấu hình. Chưa trích các bảng đó làm căn cứ, chỉ nêu
nhận định định tính kèm số bảng, hỏi lại tác giả trước khi trích số.
Chi tiết: `kiem-chung/thesis-summary-2026-11-12.md`.

## 4. Khoảng trống và câu hỏi nghiên cứu đề xuất

Khoảng trống đo được ở hai lượt chạy, xếp theo mức độ có số liệu đỡ:

1. Đồ thị xây từ tài liệu thiếu và rời: PersonalAI chống trùng lặp exact
   match, 24-27% câu không sinh đáp án dù pool chứa tài liệu vàng,
   baseline TF-IDF recall@5 0,975. Chưa biết bao nhiêu lỗi do đồ thị
   thiếu liên kết, bao nhiêu do duyệt và tổng hợp.
2. Agent thời gian học hành vi hẹp: quỹ đạo một lượt search cho
   mean_search 1,0, GRPO 40 bước không mở rộng hành vi. Chưa biết quỹ
   đạo nhiều lượt với đủ 5 công cụ thời gian ở quy mô nhỏ cải thiện bao
   nhiêu ở câu after_first/before_last, hai loại mô hình nền đạt
   0/23 và 1/23.
3. Hoàn thiện đồ thị trước khi khai thác chưa được đo: luận án cho phương
   pháp hoàn thiện tĩnh, đa phương thức và thời gian, hai bài báo cho hệ
   khai thác. Chưa có số đo hoàn thiện trước cải thiện hỏi đáp bao nhiêu,
   và hoàn thiện sai gây hại bao nhiêu.
4. Thang chấm và harness ở quy mô nhỏ: judge tự chấm sai cả hai chiều,
   harness sai làm mất toàn bộ kết quả một lượt chạy. Quy trình đánh giá
   tin cậy cho hệ đồ thị ở quy mô sinh viên chưa được chuẩn hóa trong
   hai lượt chạy này.

Câu hỏi nghiên cứu đề xuất cho khóa luận:

- RQ1: Hoàn thiện đồ thị xây từ tài liệu bằng phương pháp dự đoán liên
  kết có cải thiện chất lượng hỏi đáp đo bằng contains_gold kèm chấm
  tay mẫu bất đồng không, trên cùng tập câu hỏi và cùng pool tài liệu?
- RQ2: Lỗi hỏi đáp trên đồ thị tách theo khâu thế nào: đồ thị thiếu liên
  kết, truy hồi sai, duyệt sai, tổng hợp sai, thang chấm sai? Tỉ lệ từng
  khâu đo bằng trace đầy đủ và chấm tay mẫu bất đồng.
- RQ3: Quỹ đạo SFT nhiều lượt với đủ công cụ thời gian, dựng tự động
  không dùng teacher trả phí, cải thiện câu thứ tự thời gian
  after_first/before_last bao nhiêu so với quỹ đạo một lượt, trên cùng
  mẫu đánh giá và cùng ngân sách GPU miễn phí?
- RQ4: Nhúng lịch đại kiểu DE-RotatE-sinc dùng làm biểu diễn thời gian
  bổ trợ cho retriever hoặc agent có cải thiện truy hồi bằng chứng đúng
  khoảng thời gian không, đo bằng tỉ lệ bằng chứng chứa đáp án và
  Hits@1 cuối?

## 5. Hướng khóa luận đề xuất

Hướng chính đề xuất: hoàn thiện đồ thị trước, hỏi đáp sau, đo cải thiện
và tách lỗi theo khâu. Lý do chọn: nối đủ ba tài liệu trong một thí
nghiệm, dùng lại pipeline PersonalAI đã chạy, phương pháp hoàn thiện lấy
từ luận án, cách đo và phân tích lỗi lấy từ hai lượt chạy. Quy mô vừa
GPU miễn phí vì hoàn thiện chạy trên đồ thị nhỏ đã dựng, không huấn luyện
mô hình ngôn ngữ lớn.

Thiết kế thí nghiệm dự kiến:

- Đồ thị: pool tài liệu HotpotQA đã dùng, mở rộng dần theo ngân sách,
  giữ nguyên tập câu hỏi đánh giá để so sánh cặp.
- Hoàn thiện: một phương pháp dự đoán liên kết quy mô nhỏ, ưu tiên hướng
  Ch.2 cho thực thể mới hoặc mô hình nhúng đồ thị tĩnh cơ bản, ngưỡng
  chấp nhận liên kết dự đoán là biến thí nghiệm. Ghi số liên kết thêm,
  tỉ lệ liên kết thêm được dùng trong trace trả lời.
- Đánh giá: cùng câu hỏi, cùng cấu hình hỏi đáp, hai điều kiện đồ thị
  gốc và đồ thị đã hoàn thiện. Chấm contains_gold kèm chấm tay mẫu bất
  đồng, khoảng Wilson, paired win/loss theo từng câu.
- Phân tích lỗi: trace đầy đủ từng bước gồm kế hoạch, clue-query, đường
  đi đồ thị, tài liệu truy hồi, prompt tổng hợp. Đây là phần còn thiếu
  của Bài 1, bổ sung trước khi chạy thí nghiệm chính.
- Ablation: ngưỡng hoàn thiện, bật/tắt plan enhancement trên đồ thị đã
  hoàn thiện, so với số P2/P3a đã có.

Hướng dự phòng 1: quỹ đạo thời gian nhiều lượt cho TKG-Thinker thu nhỏ.
Dựng quỹ đạo tự động dùng đủ 5 công cụ thời gian từ đáp án vàng tập train,
SFT QLoRA như tầng B, đánh giá cùng mẫu 200 câu, đọc riêng
after_first/before_last. Dùng lại adapter, harness và quy trình cổng đã
có. Rủi ro chính: quỹ đạo tự dựng theo mẫu vẫn hẹp hơn quỹ đạo teacher.

Hướng dự phòng 2: thử nghiệm nhỏ DE-RotatE-sinc trên tập con ICEWS14 theo
Ch.4 luận án, đối chiếu định tính với bảng của luận án kèm cảnh báo số
liệu chưa xác minh. Hướng này đứng riêng, không nối hệ hỏi đáp, chỉ chọn
khi thầy muốn đào sâu một chương luận án.

Không đề xuất: tái hiện đầy đủ hai bài báo ở quy mô gốc, huấn luyện
teacher trả phí, chạy baseline đầy đủ của hai bài báo. Các phần này vượt
ngân sách GPU miễn phí đã đo.

## 6. Kế hoạch tiếp theo

1. Triệu duyệt báo cáo Bài 1, Bài 2 và bản tổng hợp này. Gửi thầy sau khi
   duyệt, kèm câu hỏi xin ý kiến hướng khóa luận ở mục 7.
2. Bổ sung chứng cứ còn thiếu nếu thầy yêu cầu: trace đầy đủ PersonalAI,
   dữ liệu từng câu SFT/GRPO vào repo, Hits@1 theo loại câu hỏi ba mốc
   TKG-Thinker, thống kê đồ thị P2/P3b, seed/temperature/cache.
3. Chốt hướng khóa luận với thầy, viết đề cương theo hướng được chọn:
   câu hỏi nghiên cứu, dữ liệu, phương pháp, thang đo, ngân sách GPU
   miễn phí, cổng dừng từng giai đoạn như tầng B.
4. Chạy thí nghiệm thí điểm của hướng đã chốt ở quy mô nhỏ nhất đo được,
   báo số kèm khoảng tin cậy trước khi mở rộng.

## 7. Câu hỏi xin ý kiến thầy

- Hướng chính hoàn thiện đồ thị trước, hỏi đáp sau có đúng trọng tâm thầy
  muốn không, hay thầy ưu tiên đào sâu agent thời gian của TKG-Thinker?
- Phương pháp hoàn thiện nào trong luận án phù hợp quy mô khóa luận:
  học chuyển giao Ch.2, nhúng lịch đại Ch.4, hay mô hình nhúng đồ thị cơ
  bản ngoài luận án?
- Tập dữ liệu khóa luận nên giữ HotpotQA/MULTITQ đã có số mốc, hay chuyển
  miền chuyên biệt, ví dụ tài chính-ngân hàng đúng miền của cô Anh?
- Một số bảng luận án có điểm chưa nhất quán giữa các chỉ số, em xin xác
  minh cách trích số đúng trước khi dùng làm căn cứ so sánh.
- Ngân sách GPU miễn phí và thời gian khóa luận thầy kỳ vọng ở mức nào để
  chốt quy mô thí nghiệm và số câu đánh giá đủ phân biệt chênh lệch?

## 8. Trạng thái chứng cứ

- Repo public `letrieu728/khoa-luan-thay-thuy`, quyết định giữ public hay
  chuyển private chờ Triệu chốt.
- Biểu đồ hai bài là ảnh panel W&B xuất từ run thật, trong
  `../01-personalai-2.0/hinh-anh/` và `../02-tkg-thinker/hinh-anh/`.
- Dữ liệu từng câu PersonalAI P2/P3a/P3b trong
  `../01-personalai-2.0/du-lieu/`. Dữ liệu từng câu TKG-Thinker tầng B và
  adapter giữ ở Kaggle Output, repo giữ summary và báo cáo.
- Chưa gửi thầy bất kỳ báo cáo nào trong hai bài và bản tổng hợp này.
