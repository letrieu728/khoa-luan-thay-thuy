# Kế hoạch mở rộng: Modal, Colab, Bài 1 trước Bài 2

Ngày lập: 21/12/2026. Thứ tự chốt: làm hết mở rộng Bài 1 PersonalAI 2.0
trước, xong mới tới mở rộng Bài 2 TKG-Thinker. Trong từng bài, việc quan
trọng và là điều kiện của việc sau làm trước. Không soạn thư gửi thầy
trong kế hoạch này.

Trạng thái mở rộng đã xong, không làm lại: TKG quỹ đạo nhiều lượt
Hits@1 0,610, chẩn đoán 46 câu khó, kiểm định cặp thắng SFT một lượt
37-9 và thắng GRPO 30-8. Phần Bài 2 trong kế hoạch này là các bước còn
lại sau hai kết quả đó.

## 1. Modal: số đo tài khoản và giá

Kiểm tra 21/12/2026 bằng Modal CLI, profile `letrieu728`,
`modal billing summary` và `modal billing rates`. Đây là số đo tài
khoản, không phải giá công bố.

| Tháng | Chi phí đo được (USD) | Tín dụng đã trừ (USD) | Đã thanh toán (USD) |
| --- | --- | --- | --- |
| 10/2026 | 0,246 | 0,230 | 0 |
| 11/2026 | 30,608 | 29,140 | 0 |
| 12/2026 tới 21/12 | 17,833 | 16,760 | 0 |

Phân rã 12/2026: deployed apps 16,510; ephemeral apps 0,249; volumes
1,060 được trừ toàn bộ bằng free storage; egress 0,012 được trừ bằng
hạn mức egress. Danh sách app đang chạy tại thời điểm kiểm tra: trống.
Phần lớn tín dụng tháng 12 đã tiêu vào deployed apps trước đó, không
phải hai bài khóa luận. Tháng 11/2026 chi phí đo được 30,608 USD vượt
tín dụng 30 USD của gói Starter, tín dụng đã trừ 29,140 USD, đã thanh
toán 0; cơ chế trừ phần vượt chưa rõ, chỉ xác nhận billed bằng 0 trên
số đo CLI.

Giá công bố và hạn mức gói, nguồn https://modal.com/pricing đọc
21/12/2026: gói Starter 0 USD/tháng, 30 USD tín dụng miễn phí mỗi
tháng, 10 GPU đồng thời, 1 TiB egress miễn phí mỗi tháng. Vượt tín
dụng thì thanh toán theo giây, không cần mua trước. Có thể đặt ngân
sách workspace để chặn chi tiêu.

Suy ra từ số đo và gói Starter, ghi rõ là suy luận vì CLI không trả
trường số dư: tín dụng tháng 12 trước E1.1 còn khoảng
30 - 16,760 = 13,24 USD, sau E1.1 còn **13,17 USD** (đối chiếu mục 6),
hết hạn cuối tháng, tháng 1/2027 có 30 USD mới. Trước phiên chạy đầu
tiên phải đối chiếu số dư trên trang quản trị Modal và đặt ngân sách
workspace bằng đúng phần tín dụng còn lại để không phát sinh thanh
toán thật.

Giá theo giờ từ `modal billing rates` của tài khoản, 21/12/2026:

| Tài nguyên | USD/giờ |
| --- | --- |
| GPU T4 16 GB | 0,590 |
| GPU L4 24 GB | 0,800 |
| GPU A10G 24 GB | 1,100 |
| GPU A100 40 GB | 2,100 |
| GPU A100 80 GB | 2,500 |
| CPU | 0,0473 mỗi core |
| RAM | 0,008 mỗi GiB |

Chi phí trọn gói ước tính một container 2 core, 16 GiB RAM cộng thêm
0,222 USD/giờ: T4 khoảng 0,81 USD/giờ, A10G khoảng 1,32 USD/giờ,
A100 40 GB khoảng 2,32 USD/giờ. CPU và RAM tính theo mức dùng thật
hoặc mức yêu cầu, lấy mức cao hơn, nên giảm yêu cầu xuống mức tối
thiểu chạy được.

Quy đổi tín dụng còn lại tháng 12 sau E1.1, 13,17 USD: khoảng 16 giờ T4 trọn
gói, 10 giờ A10G, hoặc 5,7 giờ A100 40 GB. Tín dụng tháng 1, 30 USD:
khoảng 37 giờ T4, 23 giờ A10G, hoặc 13 giờ A100 40 GB.

Giới hạn kĩ thuật khi đưa việc lên Modal: stack PersonalAI gồm sáu
dịch vụ Neo4j, Qdrant, OpenSearch, MongoDB, Redis, Ollama đã chạy
chứng minh trong notebook Kaggle. Modal hợp việc một container: chấm
judge, embedding đối sánh thực thể, huấn luyện RotatE, SFT và GRPO
TKG. Việc hỏi đáp toàn pipeline giữ trên Kaggle, chỉ chuyển Modal khi
đóng gói một container chạy đủ sáu dịch vụ và khói thử đạt.

## 2. Google Colab miễn phí: hạn mức hiện hành

Nguồn chính thức Google, https://research.google.com/colaboratory/faq.html
đọc 21/12/2026:

- Miễn phí, có GPU và TPU, tài nguyên không bảo đảm và không không
  giới hạn, hạn mức dùng dao động theo thời gian.
- Google không công bố hạn mức tổng, thời gian chờ nhàn, tuổi thọ máy
  ảo tối đa chi tiết, hay loại GPU cấp. Chỉ công bố trần phiên: bản
  miễn phí notebook chạy tối đa 12 giờ, tùy khả dụng và mẫu sử dụng.
- Runtime hết hạn khi nhàn. Đóng trình duyệt thì máy ảo bị xóa.
- GPU bản miễn phí bị hạn chế nặng; loại GPU thay đổi theo thời gian.
  Thực tế thường gặp T4 16 GB, nhưng đây là quan sát, không phải cam
  kết của Google, không ghi thành hạn mức.
- Hành vi cấm trên bản miễn phí gồm SSH, điều khiển từ xa, bỏ qua giao
  diện notebook, worker phân tán. Không dùng các cách giữ phiên giả tạo.

Kết luận dùng Colab: dự phòng phiên ngắn tương tác, tối đa vài giờ,
checkpoint lưu ra Drive hoặc GitHub sau mỗi giai đoạn. Không đặt phiên
SFT, GRPO dài hay pipeline sáu dịch vụ lên Colab làm đường chính vì
không có hạn mức bảo đảm và không chạy nền.

## 3. Kaggle, căn cứ đối chiếu

Hạn mức 30 giờ GPU mỗi tuần, đặt lại 07:00 thứ Bảy giờ Việt Nam, lượt
tiếp theo 07:00 26/12/2026. Tuần hiện tại đã dùng phần lớn, còn ít.
Kaggle là đường chính cho pipeline PersonalAI và phiên TKG dài vì đã
chạy chứng minh, có Secret W&B, Output lưu adapter và dữ liệu thô.

## 4. Mở rộng Bài 1 PersonalAI 2.0, làm trọn trước

Thứ tự ưu tiên: E1.1 bảo vệ thang chấm, E1.2 đóng băng đồ thị và trace
là điều kiện kết luận, E1.3 chuẩn hóa thực thể là hướng chính, E1.4 đo
hiệu quả, E1.5 reranker, E1.6 mở mẫu chỉ khi có tín hiệu.

| Thứ tự | Việc | GPU giờ ước tính | Nơi chạy | Chi phí Modal ước tính | Cổng dừng |
| --- | --- | --- | --- | --- | --- |
| 1 | E1.1 Kiểm chứng judge (đã xong 21/12/2026, metered khoảng 0,13 USD, tín dụng trừ tăng 0,07 USD, billed 0): chấm cặp hai thứ tự đầu ra P2, P3a, P3b, tỉ lệ đổi phán quyết, kappa với chấm tay (kappa với chấm tay chưa làm) | 1-2 giờ T4 | Modal T4, một container Ollama Qwen2.5 7B (kế hoạch gốc; thực tế chạy Qwen2.5-7B-Instruct 4-bit NF4 với chat template thay Ollama, thời gian hàm khoảng 2,5 phút; cột GPU giờ và chi phí là ước tính trước khi chạy) | 0,8-1,6 USD | Có kappa A-B và tỉ lệ đổi phán quyết (kappa với chấm tay chưa làm); judge không đạt thì thang chính đổi sang contains_gold kèm chấm tay mẫu, dừng mọi kết luận dựa judge |
| 2 | E1.2 Đóng băng đồ thị dùng chung, trace đầy đủ kế hoạch, clue-query, đường đi, tài liệu, prompt, thống kê đồ thị P2, P3b. Trạng thái: đồ thị đóng băng và QA 100 câu đã xong trên Kaggle, cổng trace chưa đạt đầy đủ (4/6 trường trích rỗng), chưa chạy E1.4; báo cáo `01-personalai-2.0/mo-rong/bao-cao-e12-do-thi-dong-bang-trace.md` | 3-5 giờ, phần lớn CPU và dịch vụ | Kaggle notebook pipeline đã chứng minh; Modal chỉ khi đóng gói một container đạt khói thử | 0 USD trên Kaggle; Modal T4 2,4-4,1 USD nếu chuyển được | Trace đủ cho 100 câu, một đồ thị đóng băng dùng cho mọi điều kiện so sánh; thiếu trace thì không chạy E1.4 |
| 3 | E1.3 Chuẩn hóa thực thể, chống trùng lặp kiểu EDC, Ditto, ngưỡng gộp là biến thí nghiệm | 2-4 giờ GPU embedding, còn lại CPU | Modal T4 hoặc A10G cho embedding e5 và đối sánh cặp; CPU local cho chặn ứng viên | T4 1,6-3,2 USD | Precision gộp trên mẫu chấm tay tối thiểu 0,9, số đỉnh và cạnh trước sau đo được; dưới ngưỡng thì tăng ngưỡng, không gộp hàng loạt |
| 4 | E1.4 Hỏi đáp đồ thị gốc so đồ thị đã chuẩn hóa, cùng 100 câu, cùng đồ thị đóng băng | 2-4 giờ GPU | Kaggle pipeline; thay thế Colab nếu phiên ngắn và checkpoint từng phần | 0 USD trên Kaggle | Paired win/loss, contains_gold, judge phụ thứ tự A kèm chấm tay mẫu bất đồng, độ trễ, báo cả kết quả âm; chênh trong nhiễu thì không mở mẫu |
| 5 | E1.5 RotatE điểm ưu tiên duyệt hoặc PPR reranker kiểu HippoRAG 2, chọn một theo E1.4 | 3-6 giờ | Modal T4 huấn luyện RotatE hoặc CPU PPR; hỏi đáp đo trên Kaggle | T4 2,4-4,9 USD phần huấn luyện | Recall supporting facts, both@2, both@5 cải thiện trên thí điểm mới chạy hỏi đáp đầy đủ |
| 6 | E1.6 Mở mẫu đánh giá, pool tài liệu gây nhiễu, báo cáo mở rộng Bài 1 | 6-12 giờ GPU | Kaggle sau đặt lại hạn mức; Modal A10G chỉ khi pipeline một container đã chứng minh | Kaggle 0 USD; Modal A10G 7,9-15,8 USD | Chỉ mở khi E1.4 hoặc E1.5 có tín hiệu ngoài nhiễu n=100 |

Tổng Bài 1: GPU khoảng 11-22 giờ theo lộ trình gốc, cộng phần CPU và
dịch vụ. Phần đưa lên Modal hợp lí E1.1, E1.3, E1.5 tổng khoảng 6-12
giờ T4, chi phí 4,9-9,7 USD, vừa tín dụng tháng 12 còn khoảng
13,17 USD. Phần pipeline E1.2, E1.4, E1.6 giữ Kaggle miễn phí, chạy
sau 26/12 theo tuần hạn mức. Colab chỉ đỡ phiên judge hoặc embedding
ngắn khi Kaggle và Modal đều bận.

Điều kiện xong Bài 1: báo cáo mở rộng có thang chấm đã kiểm chứng,
đồ thị đóng băng kèm trace, kết quả chuẩn hóa thực thể hai chiều,
reranker có hoặc không có tín hiệu ghi rõ, mọi số kèm mẫu và khoảng
tin cậy. Xong mới chuyển Bài 2.

## 5. Mở rộng Bài 2 TKG-Thinker, sau Bài 1

Mốc hiện tại: nhiều lượt Hits@1 0,610, after_first và before_last cùng
0,087, ép ngân sách 3 lượt làm answered tụt, oracle chỉ 7/46. Ưu tiên
sửa neo và suy luận mốc cực trị trước ablation rộng.

| Thứ tự | Việc | GPU giờ ước tính | Nơi chạy | Chi phí Modal ước tính | Cổng dừng |
| --- | --- | --- | --- | --- | --- |
| 1 | Dữ liệu từng câu ba mốc và mốc nhiều lượt vào repo, bảng theo loại câu, kiểm định cặp đầy đủ | 0 giờ GPU | CPU local, tải Output Kaggle | 0 USD | File thô đủ bốn mốc trong repo, số khớp báo cáo |
| 2 | SFT sửa neo câu khó: quỹ đạo after_first, before_last neo từ câu hỏi thay oracle, dạy chọn mốc cực trị | 6-8 giờ T4 | Kaggle sau Bài 1; Modal A10G nếu cần rút thời gian, tốc độ phải đo khói thử trước khi quy đổi | T4 4,9-6,5 USD; A10G cùng số giờ 7,9-10,6 USD, giờ thật có thể ít hơn | Khói thử 20 câu answered tối thiểu 16/20, đọc tay đầu ra thô; đánh giá 200 câu so mốc 0,610, báo riêng hai loại khó |
| 3 | GRPO trên adapter nhiều lượt hoặc adapter sửa neo, chọn adapter tốt hơn ở bước 2 | Khoảng 6,4 giờ T4 theo số đo GRPO trước | Kaggle hoặc Modal A10G | T4 khoảng 5,2 USD | Reward theo bước, thoái lui adapter SFT nếu Hits@1 kém hơn, paired win/loss |
| 4 | Ablation reward hoặc ngân sách công cụ, một biến mỗi lượt | Trên 8 giờ mỗi lượt đầy đủ, rút ngắn còn 3-4 giờ một biến | Kaggle tuần hạn mức riêng; Modal chỉ một biến quan trọng nhất | T4 2,4-3,2 USD cho lượt rút ngắn | Đọc xu hướng reward và hành vi công cụ, không kết luận ý nghĩa từ chênh vài câu trên n=200 |
| 5 | Reranker nhúng DE hoặc TNTComplEx cho bằng chứng | 2-5 giờ, phần lớn CPU hoặc T4 ngắn | Modal T4 hoặc CPU local | T4 1,6-4,1 USD | MRR, Hits@k của nhúng và tỉ lệ bằng chứng chứa đáp án có số trước khi gắn agent |
| 6 | Chuyển giao CronQuestions, khói thử định dạng riêng | 4-8 giờ | Kaggle hoặc Colab phiên đánh giá ngắn có checkpoint | T4 3,2-6,5 USD nếu Modal | Khói thử định dạng đạt cổng mới đánh giá chuyển giao |

Tổng Bài 2 phần GPU chính: khoảng 18-29 giờ tùy ablation và chuyển
giao. Chia theo tuần Kaggle 30 giờ sau khi Bài 1 xong, hoặc dùng tín
dụng Modal tháng 1, 30 USD, cho SFT sửa neo và GRPO trên T4 khoảng
10,1-11,7 USD, giữ phần còn lại cho reranker và lượt lỗi. Không dùng
A100 cho việc T4 đã chạy chứng minh, trừ khi khói thử đo được tốc độ
tăng đủ bù giá gấp 3,6 lần T4.

## 6. Lịch chi tiêu và thứ tự chạy

1. E1.1 judge đã chạy xong 21/12/2026 trên Modal T4, billed 0, thời
   gian hàm khoảng 2,5 phút, nhanh hơn ước tính 1-2 giờ trong bảng
   mục 4; ước tính GPU giờ cho việc một container tương tự cần rà lại
   theo nhịp thật này. Đối chiếu tín dụng tháng 12: metered cost tăng
   17,833 lên 17,96 USD (tăng khoảng 0,13), tín dụng đã trừ tăng
   16,760 lên 16,83 USD (tăng 0,07), tín dụng còn lại
   30 - 16,83 = 13,17 USD. Chênh metered và tín dụng đã trừ trước
   E1.1 là 1,073 USD, khớp trong sai số làm tròn 0,001 USD với phần
   volumes 1,060 USD trừ bằng free
   storage cộng egress 0,012 USD trừ bằng hạn mức egress ở phân rã
   trên; số sau E1.1 làm tròn hai chữ số thập phân nên không cộng
   khớp tuyệt đối. E1.1 chạy trước khi đặt ngân
   sách workspace vì CLI không đặt được; ngân sách vẫn chưa đặt, phải
   đặt trên trang quản trị và đối chiếu số dư trước phiên Modal tiếp
   theo, chặn ở phần tín dụng còn lại để không phát sinh thanh toán
   thật.
2. Song song không GPU: chuẩn bị đóng băng đồ thị, trace, dữ liệu đối
   sánh thực thể, notebook E1.3. Không chạy pipeline nặng trước hạn
   mức Kaggle đặt lại 26/12.
3. Từ 26/12, tuần Kaggle mới: E1.2 và E1.4 pipeline trên Kaggle; E1.3
   và E1.5 phần một container trên Modal bằng tín dụng tháng 12 còn
   lại, hết thì chờ tín dụng tháng 1.
4. E1.6 chỉ mở khi có tín hiệu. Báo cáo Bài 1 xong mới mở Bài 2.
5. Bài 2 theo thứ tự bảng mục 5, ưu tiên SFT sửa neo rồi GRPO, ablation
   và CronQuestions sau cùng.
6. Colab miễn phí chỉ là dự phòng phiên ngắn tương tác, không nằm trên
   đường tới hạn.

Mọi phiên chạy ghi log, cấu hình, đầu ra thô, biểu đồ sinh thật trên
W&B từ ghi theo bước, trích panel có ý nghĩa đẩy GitHub. Số chưa chạy
ghi chưa có số. Chi phí thật đối chiếu `modal billing summary` sau
mỗi phiên Modal, dừng khi tín dụng còn lại dưới 1 USD.
