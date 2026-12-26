# Khóa luận tốt nghiệp - thử nghiệm hai bài báo thầy Thụy giao

Repo được gom và đẩy lên GitHub ngày 18/12/2026, công việc gốc từ tháng 11/2026 ghi ngày trong từng file. Repo public của Lê Quốc Triệu (K69, Hệ thống thông tin, VNU-UET), dùng để chuẩn bị
khóa luận tốt nghiệp dưới sự hướng dẫn dự kiến của PGS.TS Hà Quang Thụy.

Thầy giao thử nghiệm hai bài báo, kèm luận án Tiến sĩ của TS. Nguyễn Thị Thùy Anh về
hoàn thiện đồ thị tri thức để đọc nền:

1. **PersonalAI 2.0** - arXiv:2605.13481, mã nguồn gốc `Dzigen/PersonalAI`.
2. **TKG-Thinker** - EMNLP 2026, arXiv:2602.05818, mã nguồn gốc `carryTatum/TKG-Thinker`.

Nguyên tắc xuyên suốt: làm xong bài này mới chuyển sang bài kia. Chỉ gọi là tái hiện
khi chạy đúng phương pháp của bài trên dữ liệu của bài. Phần đánh giá mô hình nền,
bản thu nhỏ và mọi độ lệch cấu hình đều ghi rõ nhãn, không trộn với kết quả của bài báo.
Toàn bộ chạy bằng công nghệ miễn phí, chi phí 0 đồng, không dùng Modal. Báo cáo gửi
thầy chỉ gửi sau khi Triệu duyệt.

## Trạng thái hiện tại (20/12/2026)

- Phần chuẩn bị trước khi thực hiện đã xong và nằm trong repo này: tóm tắt, kiểm chứng
  số liệu từ nguồn gốc, báo cáo sẵn sàng giai đoạn 0, stack tối thiểu cho PersonalAI,
  bản sửa lỗi repo TKG-Thinker, notebook Colab/Kaggle, script dựng corpus và harness
  đánh giá, kèm bằng chứng và mã băm dữ liệu.
- **Bài 1 PersonalAI 2.0 hoàn thành.** P1 khói thử: Memorize 2,319 tài liệu/phút,
  EM 2/20, độ trễ 16,1 giây/câu. P2/P3a/P3b trên 100 câu HotpotQA, pool 200 tài
  liệu vàng: điểm chấm tay câu bất đồng 59/56/57 trên 100, contains_gold 53/47/49, độ trễ
  trung bình 34,9/42,5/36,0 giây/câu. Báo cáo Bài 1:
  `01-personalai-2.0/bao-cao-bai-1-personalai-2.0.md`, chưa gửi thầy.
- **Bài 2 TKG-Thinker tầng B thu nhỏ SFT LoRA + GRPO hoàn thành 20/12.** SFT
  QLoRA xong 19/12: 1.286 quỹ đạo, 321 bước, loss cuối 0,010862. Đánh giá
  lượt đầu answered 0/200 do lỗi harness sinh/parse; chẩn đoán sửa harness
  đánh giá lại Hits@1 0,470 (94/200), EM 0,470, answered 200/200,
  mean_search 1,0, qua cổng GRPO. GRPO 40 bước xong 20/12, đánh giá lại
  200 câu Hits@1 0,500 (100/200), EM 0,500, answered 200/200, mean_search
  1,0, giữ adapter-grpo; hơn SFT 0,030, khoảng Wilson 95% chồng lấp nên
  chưa kết luận ý nghĩa thống kê trên mẫu 200 câu. Báo cáo:
  `02-tkg-thinker/ket-qua-tier-b/bao-cao-chan-doan-sft.md` và
  `02-tkg-thinker/ket-qua-tier-b/bao-cao-grpo.md`. Báo cáo Bài 2 hoàn chỉnh:
  `02-tkg-thinker/bao-cao-bai-2-tkg-thinker.md`. Tổng giờ GPU tầng B khoảng
  15,0 giờ, trần 20 giờ.
- **TKG-Thinker đã có kết quả tầng A** (đánh giá mô hình nền, làm sớm ngày 26/11/2026):
  Qwen2.5-7B-Instruct chưa huấn luyện, lượng tử hóa 4-bit NF4, 200 câu MULTITQ phân
  tầng, Hits@1 0,2700 (54/200), EM-style 0,2200 (44/200). Đây không phải kết quả
  TKG-Thinker của bài báo (bài báo đã huấn luyện SFT + GRPO, đạt 0,855). Lưu ý:
  trường `backend` trong `summary.json` ghi "8-bit" là nhãn cũ chưa cập nhật, cấu hình
  đã kiểm chứng là 4-bit NF4.
- Luận án của cô Anh đã đọc toàn văn. Một số bảng số có điểm chưa nhất quán giữa các
  chỉ số, nên chưa trích các bảng đó, chỉ nêu nhận định định tính kèm số bảng.
- **Hai bài hoàn thành, bản tổng hợp đã lập 20/12/2026:**
  `docs/tong-hop-hai-bai-va-huong-khoa-luan.md` nối PersonalAI 2.0,
  TKG-Thinker và luận án của cô Anh, đề xuất hướng khóa luận hoàn thiện đồ
  thị trước, hỏi đáp sau, kèm câu hỏi nghiên cứu và câu hỏi xin ý kiến thầy.
  Chưa gửi thầy, chờ Triệu duyệt.
- **Hướng mở rộng hai bài đã lập 20/12/2026:**
  `docs/huong-mo-rong-hai-bai.md` gồm tài liệu nền, baseline và đối thủ
  trực tiếp đã kiểm chứng, đánh giá hướng mở rộng xếp hạng ưu tiên, lộ
  trình từng bài theo giai đoạn kèm cổng dừng, công nghệ và thời gian ước
  tính trên Kaggle/Colab miễn phí.
- **Mở rộng TKG quỹ đạo nhiều lượt xong 20/12/2026:** 1.200 quỹ đạo cân bằng
  200/loại, đủ năm công cụ thời gian, SFT QLoRA, đánh giá cùng 200 câu
  Hits@1 0,610 (122/200), answered 200/200, mean_search 2,0. Kiểm định cặp:
  thắng SFT một lượt 37-9, p=4,056e-05; thắng GRPO 30-8, p=0,000472. Chẩn
  đoán 46 câu after_first, before_last: ngân sách 3 lượt 1/46 hits,
  answered 16/46; bằng chứng oracle 7/46, answered 46/46, mốc 4/46. Báo
  cáo: `02-tkg-thinker/mo-rong-quy-dao/bao-cao-e2-multiturn-sft.md` và
  `02-tkg-thinker/mo-rong-quy-dao/bao-cao-chan-doan-cau-kho-e24.md`. Bước
  nặng tiếp theo chờ hạn mức Kaggle đặt lại 07:00 26/12/2026.
- **Kế hoạch mở rộng Modal và Colab đã lập 21/12/2026:**
  `docs/ke-hoach-mo-rong-modal-colab.md` gồm số đo tài khoản Modal,
  hạn mức Colab miễn phí theo nguồn Google, thứ tự làm hết mở rộng
  Bài 1 trước rồi mới Bài 2, GPU giờ, chi phí ước tính và cổng dừng
  từng việc.
- Nháp báo cáo giữa kỳ đã soạn ngày 10/12/2026, chưa gửi thầy.

Lịch cũ neo theo ngày tháng 11-12/2026 nằm ở `docs/lich-thuc-hien-ban-22-11-2026.md`
để đối chiếu. Lộ trình dưới đây tính theo tuần tương đối, bắt đầu lại từ khi Triệu
chốt ngày khởi động, không dùng lại các mốc ngày đã qua.

## Lộ trình thực hiện

### Giai đoạn 0 - Chuẩn bị (đã xong)

- [x] Đọc và kiểm chứng cả ba tài liệu từ nguồn gốc: `docs/kiem-chung/`.
- [x] Tóm tắt ba tài liệu và kế hoạch tổng thể: `docs/tom-tat-va-ke-hoach-3-tai-lieu.md`.
- [x] Kiểm tra hai repo gốc, dữ liệu và nền tảng miễn phí: `chuan-bi/giai-doan-0/`.
- [x] Soạn stack tối thiểu PersonalAI và notebook chạy thử:
  `01-personalai-2.0/stack-toi-thieu/`, `01-personalai-2.0/kaggle-personalai-p1.ipynb`.
- [x] Soạn bản sửa 5 lỗi repo TKG-Thinker: `02-tkg-thinker/ban-sua-loi-repo/`.
- [x] Dựng corpus MULTITQ, chuẩn bị harness đánh giá và notebook tầng A:
  `02-tkg-thinker/chuan-bi-du-lieu-va-danh-gia/`.
- [x] Ghi nguồn, kích thước và mã băm của dữ liệu lớn không đưa vào repo:
  `data/README.md`.

### Bài 1 - PersonalAI 2.0 (hoàn thành 19/12/2026)

Làm trọn bài này trước, chưa mở phần huấn luyện của TKG-Thinker.

- [x] **P0 - Dựng stack.** Chạy stack tối thiểu 6 service (Neo4j, Qdrant, OpenSearch,
  MongoDB, Redis, Ollama) thay cho file compose gốc 15 service, kiểm tra từng service
  và chạy được một ví dụ của repo gốc. Xong khi stack lên ổn định hoặc có ghi chép lỗi
  cụ thể kèm phương án thay thế. Không kéo dài quá 2 ngày ở bước này.
- [x] **P1 - Khói thử.** Dựng đồ thị bộ nhớ từ khoảng 20 tài liệu, chạy 20 câu hỏi,
  giữ ít nhất một trace đầy đủ gồm kế hoạch tìm kiếm, truy vấn gợi ý và bằng chứng
  truy hồi. Đo tốc độ xây đồ thị và độ trễ mỗi câu, đối chiếu với số trong bài báo.
  Việc đầu tiên là đọc trạng thái lượt chạy Kaggle đang treo, sửa và chạy lại nếu hỏng.
- [x] **P2 - Tái hiện thu nhỏ.** Mở rộng đồ thị đủ cho 100 câu HotpotQA đầu tiên, chạy
  cấu hình BS+NR có tăng cường kế hoạch, chấm bằng mô hình phán xét chạy cục bộ.
  Xong khi có bảng điểm 100 câu đặt cạnh cột HotpotQA của bài báo, ghi rõ mọi độ lệch.
- [x] **P3 - Ablation một biến.** Trên cùng 100 câu và cùng pool 200 tài liệu, đồ thị dựng lại mỗi lượt: tắt tăng cường kế
  hoạch, rồi đổi thuật toán duyệt sang BS+WC. Xong khi có bảng 3 cấu hình và kết luận
  về đóng góp của tăng cường kế hoạch.
- [x] **Phân tích lỗi.** Phân nhóm 10 câu sai theo nguyên nhân: không tìm thấy bằng
  chứng, kế hoạch sai, tổng hợp sai. Giữ một trace chạy đúng và một trace chạy sai.
- [x] **Báo cáo bài 1.** Viết báo cáo ngắn theo khung: phạm vi trung thực, cách làm,
  bảng số của mình đối chiếu bài báo, khó khăn và độ lệch, kết luận. Triệu duyệt rồi
  mới gửi thầy.

**Điều kiện qua bài 2:** P1 có số thật, P2 và P3 có bảng kết quả, hoặc có báo cáo chẩn
đoán rõ vì sao pipeline không chạy được trên nền tảng miễn phí kèm phương án đã thử.
Chưa đạt điều kiện này thì chưa chuyển bài.

### Bài 2 - TKG-Thinker (tầng B thu nhỏ, SFT + GRPO hoàn thành)

Bài 1 đã đạt điều kiện qua bài ngày 19/12/2026. Kết quả tầng A dưới đây giữ
nguyên làm mốc so sánh. Hướng ưu tiên nhất: tầng B thu nhỏ SFT LoRA + GRPO,
cổng dừng từng giai đoạn, dự phòng đào sâu tầng A nếu không khả thi.

- [x] **T0 - Sửa lỗi repo và dựng dữ liệu.** Năm lỗi của repo gốc đã xác nhận và có bản
  sửa sẵn; corpus MULTITQ đã dựng, mã băm đã ghi.
- [x] **Tầng A - Đánh giá mô hình nền.** Đã xong ngày 26/11/2026, kết quả ở
  `02-tkg-thinker/ket-qua-tier-a/`. Không chạy lại, trừ khi đổi giao thức đánh giá.
  Điểm yếu rõ nhất là câu hỏi thứ tự thời gian: after_first 0/23, before_last 1/23,
  trong khi equal đạt 0,4603 (29/63).
- [x] **Chuẩn bị tầng B.** Kế hoạch `02-tkg-thinker/ke-hoach-tang-b.md`, notebook
  `02-tkg-thinker/kaggle-tkg-tier-b.ipynb`: 2.000 quỹ đạo SFT tự dựng, QLoRA r=16,
  đánh giá đúng 200 câu tầng A, GRPO 40 bước khi qua cổng. Trần đề xuất 20 giờ GPU.
- [x] **SFT tầng B và đánh giá.** Quỹ đạo sau lọc 1.286, SFT QLoRA 321 bước,
  loss cuối 0,010862. Đánh giá harness sửa Hits@1 0,470 (94/200), answered
  200/200, qua cổng GRPO Hits@1 tối thiểu 0,35 và answered tối thiểu 150/200.
- [x] **GRPO và đánh giá lại.** 40 bước, 160 prompt, nhóm 4 rollout, reward
  công thức 5-8, reward trung bình 10 bước đầu 0,573125, 10 bước cuối
  0,631875. Đánh giá lại 200 câu Hits@1 0,500 (100/200), EM 0,500,
  answered 200/200, mean_search 1,0, giữ adapter-grpo. Mọi số ghi nhãn
  "run thu nhỏ", không so trực tiếp với 0,855 của bài báo. Báo cáo:
  `02-tkg-thinker/ket-qua-tier-b/bao-cao-grpo.md`.
- [x] **Báo cáo bài 2.** `02-tkg-thinker/bao-cao-bai-2-tkg-thinker.md`: ba mốc
  tầng A, SFT, GRPO cùng mẫu 200 câu, khoảng Wilson 95%, chẩn đoán harness,
  giới hạn và độ lệch cấu hình so với bài báo. Chưa gửi thầy.

### Tổng hợp và hướng khóa luận (hoàn thành 20/12/2026)

- [x] Nối ba tài liệu thành một pipeline: xây đồ thị tri thức (PersonalAI 2.0), hoàn
  thiện đồ thị (luận án của cô Anh), khai thác và suy luận trên đồ thị thời gian
  (TKG-Thinker).
- [x] Đề xuất hướng khóa luận từ khoảng trống rút ra ở hai bài, kèm câu hỏi xin ý kiến
  thầy.
- [x] Viết báo cáo tổng hợp hai bài, phần chưa làm được và lý do, giờ GPU miễn phí
  đã dùng, đề xuất hướng khóa luận:
  `docs/tong-hop-hai-bai-va-huong-khoa-luan.md`. Triệu duyệt rồi mới gửi.
- [ ] Tùy chọn: thử nghiệm nhỏ DE-RotatE-sinc trên tập con ICEWS14 theo chương 4 của
  luận án, chỉ trích số bảng của luận án sau khi đã hỏi lại tác giả hoặc trích kèm
  cảnh báo.

## Cấu trúc repo

| Thư mục | Nội dung |
| --- | --- |
| `docs/` | Tóm tắt ba tài liệu, lịch bản 22/11/2026, ghi chú kiểm chứng từng tài liệu |
| `chuan-bi/` | Báo cáo sẵn sàng giai đoạn 0, checklist, bằng chứng chuẩn bị |
| `01-personalai-2.0/` | Stack tối thiểu, notebook Colab/Kaggle, ghi chú dữ liệu HotpotQA, trạng thái P1 |
| `02-tkg-thinker/` | Bản sửa lỗi repo, script dựng corpus, harness và notebook tầng A, kết quả tầng A |
| `bao-cao/` | Nháp báo cáo gửi thầy, chưa gửi |
| `data/` | Nguồn, kích thước, mã băm của dữ liệu lớn và cách tải lại |
| `scripts/tao-tai-lieu/` | Script tái tạo các file tài liệu `.docx` từ đầu |

## Những gì không nằm trong repo

- Dữ liệu lớn và trọng số mô hình: MULTITQ khoảng 169 MB, corpus đã dựng khoảng 56 MB,
  mô hình e5-base-v2 khoảng 439 MB, dữ liệu HotpotQA đầy đủ. Nguồn tải và mã băm ở
  `data/README.md`, tải lại đúng bản đã kiểm chứng.
- Bản clone của hai repo gốc. Chỉ ghi commit đã kiểm chứng trong ghi chú kiểm chứng,
  clone lại từ repo của tác giả khi chạy.
- File `.docx` chính thức và PDF luận án của cô Anh. Repo giữ bản Markdown đầy đủ nội
  dung và script tái tạo `.docx`.
- Mật khẩu và khóa truy cập thật. Các mật khẩu trong file cấu hình mẫu là giá trị mặc
  định chạy cục bộ của stack, đổi trước khi mở cổng ra ngoài máy.

## Quy tắc ghi kết quả

- Mỗi lần chạy lưu log, cấu hình, commit của repo gốc và file kết quả thô.
- Số nào chưa chạy thì ghi "chưa có số", không điền số ước lượng.
- Đổi bất kỳ thông số nào so với bài báo cũng ghi rõ trong báo cáo của lần chạy đó.
