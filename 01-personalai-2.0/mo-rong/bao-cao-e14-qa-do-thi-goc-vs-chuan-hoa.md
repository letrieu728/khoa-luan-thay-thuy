# E1.4 QA một biến: đồ thị gốc và đồ thị đã chuẩn hóa

Notebook Kaggle private `personalai-e14-qa-original-vs-normalized`,
GPU T4 x2, Version 6 chạy 21:39:41 01/01/2027 đến khoảng 01:34
02/01/2027 (Asia/Ho_Chi_Minh), 14.099,4 giây. W&B project
`personalai-2.0`: điều kiện gốc run `hofpbia6`, điều kiện chuẩn hóa
run `emio5rls`.

Thiết kế một phiên: Memorize lại pool 200 tài liệu, QA 100 câu điều
kiện gốc, áp 95 cụm E1.3 theo tên thành viên trong Neo4j, xóa cache QA
và dọn chỉ mục embedding, QA lại cùng 100 câu điều kiện chuẩn hóa.
Cùng cấu hình QA P2 và trace 6 trường như E1.2 rerun. Thang chính
contains_gold kèm chấm tay mẫu bất đồng; judge phụ thứ tự A chưa chạy
riêng ở bước này.

## Kiểm chứng trước QA chuẩn hóa

- Merge: 95/95 cụm áp dụng, 196/196 tên thành viên khớp, 101 đỉnh gộp
  mất, 228 cạnh nối lại, 1 cạnh tự vòng và 68 cạnh trùng bị bỏ.
  Đỉnh 5.376 xuống 5.275, cạnh 13.331 xuống 13.262.
- Cache QA: Mongo 27 collection về 0, Redis 14 khóa về 0,
  `cache_empty_verified` true.
- Chỉ mục embedding: Qdrant object 3.460 xuống 3.359 điểm, triplet
  3.779 điểm giữ nguyên; OpenSearch bm25_nodes_object xóa 101 bản ghi.
  Tham chiếu tên đã gộp còn lại 0/0 ở Qdrant và OpenSearch,
  `index_clean_verified` true. Giới hạn: remap theo đúng chuỗi
  str_id/tên đã gộp sang canonical, văn bản tự do chứa tên đã gộp
  trong câu không đổi.
- Đồ thị gốc `hotpotqa_e14_original_100q`, graph_sha256
  `733be951e66f16a9b12e1fed5df6a9e09180318630c4e4f1d550aa808bfc89cf`.
  Đồ thị chuẩn hóa `hotpotqa_e14_normalized_100q`, graph_sha256
  `bdf694f11b8683e5119df011632b157535f483a49ab1160ddd55d511b93ed8a3`.
  Hai hash khác hash E1.3 vì phiên này Memorize lại.

## Kết quả

| Điều kiện | contains_gold | EM | error | latency trung bình |
|---|---:|---:|---:|---:|
| Gốc | 56/100 | 3/100 | 0/100 | 39,555 giây/câu |
| Chuẩn hóa | 53/100 | 3/100 | 0/100 | 41,776 giây/câu |

Paired contains_gold: chuẩn hóa thắng 4, thua 7, hòa 89, chênh
-3 điểm phần trăm, McNemar exact p = 0,5488, CI95 bootstrap chênh
[-9; 3] điểm. Paired EM: thắng 0, thua 0, hòa 100. Số trên lấy từ
`du-lieu-e14/summary.json` và đếm lại trên `paired_e14.jsonl` tải về,
khớp nhau.

Trace không rỗng hai điều kiện bằng nhau từng trường: plan_steps
100/100, extracted_entities 93, clue_queries 93, graph_paths 92,
retrieved_documents 92, synthesis_prompt 99.

## Kết luận cổng

Chuẩn hóa thực thể theo luật E1.3 không cho tín hiệu ngoài nhiễu trên
n=100: chênh -3 điểm, CI95 chứa 0, McNemar p = 0,5488. Cổng E1.6
không mở từ E1.4 (`signal_beyond_noise` false). Mẫu chấm tay bất đồng
57 câu ở `du-lieu-e14/hand_audit_sample_e14.jsonl`, chưa chấm tay.
Bước kế tiếp theo plan là E1.5 PPR reranker, cổng recall supporting
facts trước khi chạy QA đầy đủ.

## Lịch sử năm lần chạy

1. Version 2 FAILED: xóa cache QA thất bại (Mongo dropDatabase không
   đủ quyền, Redis sai auth/cổng), QA chuẩn hóa trúng cache cũ.
2. Version 3 Complete nhưng không hợp lệ: chuẩn hóa error 13/100
   KeyError md5(tên đã gộp) do chỉ mục triplet còn str_id đã gộp;
   chênh -12 điểm là artefact chỉ mục, không phải hiệu quả chuẩn hóa.
3. Version 4 FAILED ở assert chỉ mục sạch: OpenSearch gọi http vào
   cổng 9200 bắt SSL.
4. Version 5 FAILED ở cùng assert: quét cả chỉ mục hệ thống
   security-auditlog, delete_by_query trả HTTP 500 dù chỉ mục dữ liệu
   đã sạch.
5. Version 6 Complete, số chính thức ở trên.

## Dữ liệu và biểu đồ

`du-lieu-e14/`: summary, paired từng câu, QA từng câu hai điều kiện,
mẫu chấm tay, merge_report, manifest/stats và nodes/edges hai đồ thị.
Trace thô hai điều kiện (288 MB và 315 MB) giữ ở Kaggle Output và bản
tải local, không đẩy lên GitHub. Panel W&B thật 8 panel
(contains_gold/EM/latency/fields_nonempty hai run) trích lưu local ở
`01-personalai-2.0/hinh-anh/E14_*.png`; connector GitHub chỉ đẩy UTF-8
nên panel chưa lên GitHub.
