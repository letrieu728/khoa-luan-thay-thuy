# Ghi chú dữ liệu P2 — 100 câu HotpotQA đầu tiên (PersonalAI)

Ngày làm: 22/11/2026 tối (+07). Nguồn: dataset HuggingFace
`dzigen/PAI-2_PreprocessedBenchmarks`, thư mục `hotpotqa_distractor_validation`.
Toàn bộ file đã tải về `prep-2026-11-22/hotpotqa-full/` (+ file qa_pairs đã có
từ Giai đoạn 0); SHA-256 xem `week1-prep/evidence/hotpotqa-full-hashes.txt`.

## 100 câu đầu tiên lấy từ đâu

- File: `hotpotqa_qa_pairs.csv` — 2.000 dòng (+ header), cột
  `answer,question,qa_idx`.
- **100 câu đầu = 100 dòng đầu của file, theo đúng thứ tự file**
  (dòng dữ liệu 1–100). Không xáo trộn, không lấy mẫu.
- Lưu ý về `qa_idx`: đây KHÔNG phải 0..1999 liên tục. `qa_idx` giữ nguyên
  chỉ số gốc của tập HotpotQA distractor validation (7.405 câu, 0..7404);
  file này là 2.000 câu được lấy mẫu từ tập đó nên `qa_idx` rời rạc
  (min 0, max 2091 trong 2.000 câu này). Khi báo cáo, trích `qa_idx` đúng
  như trong file, đừng đánh lại số thứ tự 0..99.

## Tài liệu cần nạp cho P2 lấy từ đâu

- File: `hotpotqa-full/relevant_contexts.csv` — 3.933 context, cột
  `context,title,qa_idxes` (mỗi context liệt kê các `qa_idx` mà nó hỗ trợ).
- **Tập context của 100 câu đầu = các dòng trong `relevant_contexts.csv`
  mà `qa_idxes` giao với 100 `qa_idx` của 100 câu đầu.**
  Kiểm tra ngày 22/11: đúng **200 context** (mỗi câu HotpotQA có 2 supporting
  facts — khớp cấu trúc 2-hop của HotpotQA).
- Cách lấy (ở P2, trên máy cá nhân): đọc `qa_pairs.csv` lấy 100 `qa_idx`
  đầu, lọc `relevant_contexts.csv` theo `qa_idxes`, nạp 200 context đó
  vào graph (theo pipeline Memorize của PersonalAI).
- Đã kiểm chứng: tập `qa_idx` trong `relevant_contexts.csv` khớp CHÍNH XÁC
  tập `qa_idx` trong `qa_pairs.csv` (0 thiếu, 0 thừa) — file contexts này
  được tạo đúng cho 2.000 câu đã lấy mẫu, không phải cho toàn bộ 7.405 câu.

## File tmp_hotpotqa_cntx.csv — KHÔNG cần cho P2

- File: `hotpotqa-full/tmp_hotpotqa_cntx.csv` — 13.783 context, cùng 3 cột.
- Đây là pool context ĐẦY ĐỦ của toàn bộ 7.405 câu HotpotQA distractor
  validation (bao phủ `qa_idx` 0..7404, không thiếu câu nào);
  `relevant_contexts.csv` là tập con của nó (mọi title trong relevant đều
  có trong tmp — đã kiểm chứng).
- P2 chỉ dùng `relevant_contexts.csv`. Chỉ dùng file tmp nếu sau này mở
  rộng P2 ra ngoài 2.000 câu đã lấy mẫu (ví dụ lấy thêm câu từ tập đầy đủ
  7.405 câu) — khi đó phải ghi rõ là lệch khỏi tập đã định nghĩa ở đây.

## Số liệu thống kê (từ stats.json)

- `contexts_amount`: 3.933; `qa_pairs_amount`: 2.000.
- Độ dài context: median 384, mean ~413,7 ký tự.
- Độ dài câu hỏi: median 87, mean ~93,0 ký tự.
- Độ dài đáp án: median 13, mean ~15,3 ký tự.

## Còn lại cho P2 (làm trên máy cá nhân, tuần 5–11/12)

1. Nạp 200 context (100 câu đầu) vào graph theo pipeline Memorize.
2. Chạy 100 câu hỏi qua pipeline QA, đo theo đúng metric đã định ở P2
   (xem tài liệu tóm tắt + kế hoạch 3 tài liệu).
3. Ghi lại tốc độ build (tài liệu/phút) và độ trễ/câu để đối chiếu với
   số liệu bài báo (1,63 tài liệu/phút; 136 giây/câu).
