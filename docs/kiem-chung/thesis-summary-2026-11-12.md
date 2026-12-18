# Luận án Tiến sĩ của TS. Nguyễn Thị Thùy Anh — bản đọc ngày 12/11/2026

Nguồn: `AnhNTT_Luan-an_27-11-2025.pdf` (3.249.856 byte, 153 trang PDF, có lớp văn bản đầy đủ), tải từ mail thầy Thụy 13:59 ngày 10/11/2026. Quy ước: tr. in = số trang in trong luận án; phần chính văn tr. in = PDF tr. − 15 (Mở đầu tr. in 1 = PDF tr. 16; Kết luận tr. in 126 = PDF tr. 141). Mọi con số chép đúng như in; chỗ mâu thuẫn ghi chú rõ, không tự sửa. Chỉ đọc file PDF này, không đối chiếu 4 bài báo đã công bố hay mô hình gốc.

## 1. Thông tin thư mục

- Tên luận án (nguyên văn trang bìa): "NGHIÊN CỨU PHÁT TRIỂN CÁC KỸ THUẬT HỌC MÁY HOÀN THIỆN ĐỒ THỊ TRI THỨC" (PDF tr. 1).
- Tác giả: Nguyễn Thị Thùy Anh (Nghiên cứu sinh). Đơn vị đào tạo: ĐHQGHN, Trường Đại học Công nghệ; học tại Bộ môn Các Hệ thống thông tin, Khoa CNTT (Lời cảm ơn, PDF tr. 3). Công tác tại Học viện Ngân hàng (PDF tr. 4).
- Ngành: Hệ thống thông tin; mã số 9480104. Người hướng dẫn: 1. PGS.TS. Hà Quang Thụy; 2. PGS.TS. Phan Xuân Hiếu. Hà Nội – 2025. Metadata file: ngày tạo 27/11/2025; trường Author là "Ngan Pham Thi" (có thể là người chế bản, không phải tác giả).
- Cấu trúc: phần đầu (Lời cam đoan tr. ii, Lời cảm ơn tr. iii–iv, Mục lục tr. v–vii, Danh mục thuật ngữ tr. viii–x, Bảng ký hiệu tr. xi, Danh mục bảng tr. xii–xiii, Danh mục hình tr. xiv–xv), Mở đầu (tr. in 1–7), 4 chương (tr. in 8–125), Kết luận (tr. in 126–128), Danh mục công trình (tr. in 129), Tài liệu tham khảo (tr. in 130–138, 95 tài liệu). Không có trang hội đồng/bảo vệ, ngày bảo vệ, tóm tắt tiếng Anh.

## 2. Mục lục

- Mở đầu (tr. 1).
- Chương 1. Đồ thị tri thức và hoàn thiện đồ thị tri thức (tr. 8): 1.1 ĐTTT; 1.2 Hoàn thiện ĐTTT; 1.3 Hoàn thiện ĐTTT đa phương thức; 1.4 Hoàn thiện ĐTTT thời gian; 1.5 Độ đo (Hit@k, MR, MRR); 1.6 Xu hướng nghiên cứu và một số luận án TS; 1.7 Các vấn đề luận án giải quyết (học chuyển giao; đa phương thức; thời gian); 1.8 Kết luận.
- Chương 2. Hoàn thiện ĐTTT dựa trên học chuyển giao (tr. 49): 2.1 GloVe-GRU-KGC; 2.2 BERT/FastText-GRU-KGC đề xuất; 2.3 Thực nghiệm; 2.4 Kết luận.
- Chương 3. Hoàn thiện ĐTTT đa phương thức (tr. 74): 3.1 AdaMF-MAT; 3.2 ViT-AdaMF-MAT và T5-ViT-AdaMF-MAT đề xuất; 3.3 Thực nghiệm; 3.4 Kết luận.
- Chương 4. Hoàn thiện ĐTTT thời gian dựa trên nhúng lịch đại (tr. 101): 4.1 Nhúng lịch đại; 4.2 DE-KGC; 4.3 DE-RotatE và DE-RotatE-sinc đề xuất; 4.4 Thực nghiệm; 4.5 Kết luận.
- Kết luận (tr. 126); Danh mục công trình (tr. 129); Tài liệu tham khảo (tr. 130).

## 3. Bài toán

- ĐTTT: KG = (E, R, F), dữ kiện dạng bộ ba (thực thể đầu, quan hệ, thực thể đuôi); ĐTTT thời gian thêm thời gian thành bộ bốn (h, r, t, τ) (tr. in 1–2).
- Hoàn thiện ĐTTT (KGC / dự đoán liên kết): suy ra dữ kiện còn thiếu, điền "?" trong (?, r, t), (h, r, ?), (h, ?, t). Ví dụ: Wikidata chỉ ~30% số người có thuộc tính ngày sinh (tr. in 17). Với ĐTTT thời gian: dự đoán thực thể, quan hệ, thời gian (tr. in 35).
- 2 câu hỏi nghiên cứu (tr. in 4–5): (i) phương pháp/nguồn nào dùng thông tin bổ sung cho KGC (học chuyển giao); (ii) kỹ thuật/mô hình KGC cho miền cụ thể dùng mô hình ngôn ngữ huấn luyện trước (KGC thời gian, đa phương thức).
- 3 khoảng trống: GloVe-GRU-KGC (2021) dùng nhúng từ tĩnh, kém với từ mới; AdaMF-MAT (2024) mất cân bằng giữa các phương thức, nhúng ảnh/văn bản chưa mạnh; DE-SimplE (2020) dùng tịnh tiến + hàm sin tuần hoàn vô hạn, không mô hình tốt dữ kiện chỉ đúng trong khoảng hữu hạn.

## 4. Đóng góp theo chương

### Chương 2 — BERT/FastText-GRU-KGC (tr. in 49–73)

- Gốc: GloVe-GRU-KGC (Kocijan & Lukasiewicz 2021). Huấn luyện trước bộ mã hóa GRU trên ĐTTT mở lớn OlpBench để mã hóa tên văn bản thành vector, chuyển giao sang ĐTTT đích nhỏ, không cần đối sánh thực thể (cầu nối là văn bản). KGC nền: TuckER, ConvE hoặc 5*E.
- Đề xuất, 2 thay đổi (tr. in 54–55): (1) nhúng từ BERT-large hoặc FastText thay GloVe (BERT động theo ngữ cảnh hai chiều; FastText dùng n-gram ký tự, tạo vector cho từ mới/hiếm); (2) bộ mã hóa 2 lớp GRU + lớp FC thay vì chỉ GRU. Kiến trúc 3 thành phần: nhúng từ → mã hóa → KGC.
- Thực nghiệm: Google Colab, GPU K80/T4, 16 GB GPU, 12 GB RAM (Bảng 2.2). Huấn luyện trước trên OlpBench nhưng CHỈ DÙNG 1/10 lấy ngẫu nhiên (tr. in 64); đánh giá trên ReVerb20K, ReVerb45K, FB15K-237, WN18RR. Độ đo MR, MRR, Hit@10. Tác giả tự nêu: chỉ 1/10 OlpBench, chưa thử nhiều siêu tham số do hạn chế tài nguyên (tr. in 68).
- Bảng 2.5 (OlpBench): BERT-GRU-TuckER MR 4.300, MRR 0,100, H@10 0,997 vs gốc GRU_5*E MR 60.100, MRR 0,055, H@10 0,101.
- Bảng 2.6 (ReVerb): FastText + chuyển giao cải thiện cả 3 độ đo; với BERT, huấn luyện từ đầu tốt hơn có chuyển giao khi dùng TuckER/5*E (99,9% mẫu ReVerb20K và 99,3% ReVerb45K chứa thực thể/quan hệ không có trong OlpBench).
- Bảng 2.7 (FB15K-237/WN18RR): chênh lệch nhỏ; FB15K-237 đề xuất không hơn gốc ở MR/MRR, chỉ tốt nhất Hit@10; WN18RR BERT-GRU-TuckER tốt nhất cả 3 độ đo.
- Công bố: [AnhNTT1], KSE 2022.
- CẢNH BÁO, KHÔNG TRÍCH CHƯA XÁC MINH: (a) văn bản dưới Bảng 2.5 lẫn cột MRR/H@10 (viết MRR 0,997, thực ra 0,997 là H@10, MRR là 0,100); (b) nhiều hàng Bảng 2.6/2.7 có MR–MRR mâu thuẫn toán học, ví dụ BERT-TuckER không chuyển giao ReVerb20K: MR 46 nhưng MRR 0,996; WN18RR: MR 615 nhưng MRR 0,985. MRR ≈ 0,99 không tương thích MR lớn. Hỏi lại tác giả trước khi trích.

### Chương 3 — ViT-AdaMF-MAT và T5-ViT-AdaMF-MAT (tr. in 74–100)

- Bối cảnh: thực thể có thêm ảnh + mô tả văn bản; vấn đề trung tâm là mất cân bằng thông tin giữa các phương thức (có thực thể thiếu ảnh/văn bản).
- Gốc: AdaMF-MAT (Zhang và cộng sự 2024): AdaMF học trọng số α cho từng phương thức (cấu trúc/ảnh/văn bản) qua softmax trên điểm tanh, cộng có trọng số thành nhúng chung, chấm điểm bằng RotatE; MAT dùng bộ sinh G tạo nhúng ảnh/văn bản nhân tạo từ nhúng cấu trúc, bộ phân biệt D là hàm tính điểm. Gốc dùng mã hóa ảnh BEiT/PVE, văn bản PTE/BERT-CLS.
- Đề xuất: giữ nguyên AdaMF + MAT, chỉ thay bộ mã hóa. ViT-AdaMF-MAT: nhúng ảnh bằng ViT. T5-ViT-AdaMF-MAT: ảnh ViT + văn bản T5-small.
- Thực nghiệm: Kaggle, GPU P100 16 GB, RAM 12 GB. Dữ liệu chia 8:1:1: DB15K (12.842 thực thể, 279 quan hệ, 79.222 train), MKG-W (15.000 thực thể, 169 quan hệ, 34.196 train; văn bản ngắn, đa lĩnh vực), MKG-Y (15.000 thực thể, 28 quan hệ, 21.310 train; miền hẹp). PyTorch + HuggingFace, xây trên mã nguồn AdaMF-MAT. Độ đo MRR, Hit@1/3/10, thang phần trăm.
- Bảng 3.4 (MRR / H@1 / H@3 / H@10, %): AdaMF-MAT: DB15K 35,14/25,30/41,11/52,92; MKG-W 35,85/29,04/39,01/48,42; MKG-Y 38,57/34,34/40,59/45,76. ViT: 36,04/26,39/41,88/53,53; 36,01/29,75/38,69/47,59; 38,63/34,83/40,63/45,29. T5-ViT: 35,85/26,25/41,63/53,03; 35,33/28,88/38,08/47,00; 39,34/35,09/41,07/46,56.
- Bàn luận tác giả: DB15K và MKG-Y đề xuất tốt hơn gốc; MKG-W T5-ViT kém gốc cả 4 chỉ số (mô tả quá ngắn, thiếu ảnh nhiều). Kết luận: không có mô hình nào tốt trên mọi tập dữ liệu; chọn mô hình theo độ dài văn bản + tỷ lệ có ảnh. Công bố: [AnhNTT4], KSE 2024.
- Lưu ý: hai bảng cùng số "Bảng 3.3"; con số 800/6000 thực thể thiếu ảnh (tr. in 99) không suy ra được từ Bảng 3.2, không giải thích cách đếm.

### Chương 4 — DE-RotatE và DE-RotatE-sinc (tr. in 101–125)

- Nhúng lịch đại (DE): mỗi thực thể có vector phụ thuộc thời gian z(τ): một phần chiều tĩnh, phần còn lại (tỷ lệ γ) động theo a[e]·σ(w[e]·τ + b[e]) (CT 4-1). Ví dụ "Apple": 2000 thiên về computer/hardware, 2010 mobile/smartphone, 2020 services/AI/chips. DE ghép được với mô hình KGC tĩnh bất kỳ.
- Gốc: DE-SimplE (Goel và cộng sự 2020): DE + SimplE, hàm kích hoạt sin tuần hoàn vô hạn.
- Ý tưởng cải tiến: (a) không phải mô hình tĩnh nào ghép DE cũng tốt (DE-BoxE MRR 0,476 kém DE-SimplE 0,526 trên ICEWS14); (b) RotatE mô hình được cả 4 tính chất quan hệ (đối xứng, phản xứng, nghịch đảo, kết hợp), SimplE không mô hình được kết hợp, RotatE gọn hơn ~2 lần tham số; (c) sin lặp vô hạn, nhầm lẫn thời điểm xa–gần; sinc(x)=sin(x)/x cực đại tại tâm và giảm dần, hợp với dữ kiện chỉ đúng trong khoảng hữu hạn (vd Steve Jobs là chủ tịch Apple 1997–2011).
- DE-RotatE: thay SimplE bằng RotatE, giữ sin. DE-RotatE-sinc: thay sin bằng sinc + vector nhúng riêng cho từng ngày c_τ (CT 4-6) để phá tính đối xứng qua trục tung của sinc; thời gian chuẩn hóa về (−1, 1).
- Thực nghiệm: dựa trên mã nguồn Goel, Python + PyTorch, Colab Pro+ (K80/T4). Dữ liệu: ICEWS14 (7.128 thực thể, 230 quan hệ, 365 mốc, 72.826 train), ICEWS05-15 (10.488 thực thể, 251 quan hệ, 4.017 mốc, 386.962 train), GDELT (500 thực thể, 20 quan hệ, 366 mốc, 2.735.685 train; tập con 01/04/2015–31/03/2016). Tỷ lệ nhúng động 0,32/100 chiều, LR 0,001, dropout 0,2, batch 512; epochs ICEWS14 500, ICEWS05-15 100, GDELT 80–90 (giảm do phần cứng).
- Bảng 4.6 (ICEWS14): DE-SimplE [19] MRR 0,526, H@1/3/10 41,8/59,2/72,5. DE-RotatE: MR 184, MRR 0,538, 42,7/60,5/74,3. DE-RotatE-sinc: MR 181, MRR 0,555, 44,8/62,5/75,5 — tốt nhất mọi độ đo.
- Bảng 4.7 (ICEWS05-15): DE-RotatE-sinc 100 epochs: H@1/3/10 40,1/59,3/76,0, MR 96, MRR 0,523, 24.488,9 giây; DE-SimplE-sinc 100 epochs: 37,7/56,4/73,7, MR 104, MRR 0,499. Đề xuất chậm hơn ~45% nhưng chính xác hơn.
- Bảng 4.8 (ICEWS05-15 + GDELT): ICEWS05-15 DE-RotatE-sinc MR 92, MRR 0,528, 40,5/59,9/76,6 — tốt hơn gốc (MRR 0,513) và hơn DE-RotatE (MRR 0,495, kém cả gốc → đóng góp chính nằm ở sinc + nhúng ngày). GDELT kém gốc (MRR 0,221–0,222 vs 0,230), tác giả giải thích do dữ liệu lớn/nhiễu/biến động phi chu kỳ + chưa hội tụ. Công bố: [AnhNTT2] ACIIDS 2023, [AnhNTT3] IJCRS 2023.
- Lưu ý: Bảng 4.7 và 4.8 khác nhau cho cùng cấu hình DE-RotatE-sinc 100 epochs ICEWS05-15 (MRR 0,523 vs 0,528), không giải thích (có thể hai nền tảng Kaggle/Colab). Đoạn văn sau Bảng 4.8 lặp nguyên văn đoạn sau Bảng 4.7. Trích số phải kèm số bảng.

## 5. Hạn chế và hướng tiếp theo (theo tác giả, tr. in 127–128)

- Hạn chế: mỗi chương mới chỉ cải tiến thành phần (Ch.2 chuyển giao + mã hóa; Ch.3 nhúng ảnh/văn bản; Ch.4 mô hình tĩnh + hàm kích hoạt); một số kết quả chưa đạt kỳ vọng; phân tích lỗi chưa kỹ.
- Hướng tiếp theo: (1) học chuyển giao trên tập chuyên biệt, dùng DOGE để chẩn đoán mô hình tiền huấn luyện; (2) khung CMR cho KGC đa phương thức; (3) nối DE-RotatE với tích chập 1D–2D trên nhúng lịch đại; (4) phân tích lỗi; (5) TÍCH HỢP hoàn thiện ĐTTT vào chatbot; (6) công bố tạp chí uy tín trong 2026.
- Công trình: [AnhNTT1] KSE 2022 (transfer learning BERT/fastText, 1 trích dẫn Scopus); [AnhNTT2] ACIIDS 2023 (DE cải tiến, 1 trích dẫn); [AnhNTT3] IJCRS 2023 (time factor in DE); [AnhNTT4] KSE 2024 (impact of embeddings, multimodal).

## 6. Liên hệ với PersonalAI 2.0 và TKG-Thinker (phân tích của người đọc)

- Ba khâu của một pipeline tri thức: xây dựng → hoàn thiện → khai thác (hỏi đáp/suy luận). Nền chung: nhúng ĐTTT, dự đoán liên kết, MRR/Hit@k/MR.
- Điểm giao trực tiếp Ch.4 ↔ TKG-Thinker: cùng bộ bốn (h, r, t, τ), cùng họ dữ liệu ICEWS/GDELT. Luận án làm nội suy (điền chỗ thiếu bằng DE); TKG-Thinker làm suy luận dạng agent (SFT + RL). Bổ sung nhau.
- PersonalAI 2.0 xây KG từ tài liệu → KG thiếu/nhiễu → KGC (đặc biệt Ch.2 cho thực thể mới) có thể hoàn thiện trước khi truy hồi: pipeline trích xuất → hoàn thiện → truy hồi.
- 5 hướng khóa luận kết hợp: (1) hoàn thiện trước, hỏi đáp sau, đo cải thiện; (2) nhúng lịch đại làm biểu diễn thời gian cho agent; (3) học chuyển giao cho KG miền hẹp (vd tài chính–ngân hàng, đúng miền cô Anh); (4) đa phương thức cho GraphRAG; (5) phân tích lỗi chung (lỗi do KG thiếu hay do suy luận) — đúng điểm tác giả tự nhận chưa làm kỹ.

## 7. Hướng dẫn đọc (sinh viên năm 3, biết Python, chưa có lý thuyết KG)

- Đọc kỹ: Mở đầu (1–7); §1.1–1.2 (8–26); §1.5 độ đo (37–39); §1.7 (43–47); §2.1.4 + §2.2 (53–60); §3.1.5 + §3.2 (84–87); §4.1.2 + §4.2.2 + §4.3 (103–118); Kết luận (126–128).
- Đọc lướt: §1.3–1.4, §1.6.2, §2.2.1, §3.2.2–3.2.3, §4.1.1, cấu hình thực nghiệm chi tiết, chứng minh/tính chất.
- Tiên quyết: Ch.1 chỉ cần đồ thị cơ bản; Ch.2 cần nhúng từ, GRU, tiền huấn luyện/tinh chỉnh, BERT khái niệm; Ch.3 cần ViT/Transformer/GAN khái niệm; Ch.4 cần số phức (RotatE), sin/sinc — nặng toán nhất, đọc sau.
- 5 câu hỏi cho thầy/cô: (1) MR–MRR Bảng 2.6/2.7 mâu thuẫn, xin xác minh để trích đúng (hỏi khéo); (2) vì sao chỉ 1/10 OlpBench, có mã nguồn/tham số để tái hiện không; (3) Bảng 4.7 vs 4.8 đâu là kết quả chính thức; (4) kết hợp hoàn thiện + hỏi đáp: hoàn thiện trước hay để mô hình QA chịu KG thiếu, thí nghiệm nhỏ nào cho sinh viên năm 3; (5) nhóm cô Anh đang làm tiếp hướng nào, Triệu có thể thử phần nào ở quy mô nhỏ.

## 8. Chưa xác minh được

- Hình vẽ chỉ hiểu qua chú thích/văn bản (không xem trực quan); Hình 0.1 trích xuất vỡ nên không trích số từ hình.
- Một số công thức trích xuất vỡ ký hiệu; chỉ trích công thức đọc rõ (4-1, 4-3–4-6, 3-3–3-5).
- Lỗi chế bản: "ưNhúng" ở bìa; [AnhNTT1] vs [AnhNTTT1]; "MMR" thay cho "MRR" ở Bảng 4.7; "Bảng 3." thiếu số ở tr. in 97.
- Không có mã nguồn kèm theo; Ch.3 xây trên mã AdaMF-MAT, Ch.4 dựa trên mã Goel — không xác minh được từ file này.
