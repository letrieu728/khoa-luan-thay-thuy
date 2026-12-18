# Kiểm chứng cuối toàn bộ artifact + chuẩn bị cuối (không máy/GPU) — final-verification-2026-11-22

Ngày làm: 22/11/2026, buổi tối (+07), chạy nền. Toàn bộ $0, không GPU, không tốn
tiền, không dùng Modal, không hỏi người dùng.
Phạm vi: (1) kiểm chứng ĐỘC LẬP lại toàn bộ artifact đã chuẩn bị trong các phiên
trước (corpus, model e5, 4 script T0, compose tối thiểu, dữ liệu MULTITQ);
(2) bản nháp eval harness Tier A; (3) tải nốt dữ liệu HotpotQA cho P2;
(4) checklist sẵn sàng cuối cùng. Phương pháp: chỉ đọc text / lệnh kiểm chứng
chỉ-đọc (`wc`, `sha256sum`, `head`, `tail`, `bash -n`, `yaml.safe_load`,
đọc JSON/CSV bằng parser) — đúng §0 của `phase0-readiness.md`. Không chạy,
import, load hay thực thi bất kỳ code/model nào từ repo ngoài.

## 1. Kiểm chứng độc lập toàn bộ artifact — KẾT QUẢ: KHỚP HẾT, 2 đính chính nhỏ

### 1.1 corpus_full.jsonl — KHỚP
- `wc -l`: **461.329 dòng**; kích thước **56.297.740 byte**; SHA-256
  `8ea0fae8637051ef492192e177190dfaad837dd1c1fcf067a00862ca425225ce` —
  khớp đúng `corpus_full.jsonl.stats.json` (input 461.329, malformed 0,
  bad_date 0, duplicates 0).
- Sắp xếp thời gian tăng dần: kiểm tra toàn bộ cột `time` bằng Python —
  **sorted_asc = True**, từ `2005-01-01` đến `2015-12-31`.
- Id liên tục: kiểm tra toàn bộ 461.329 dòng — **id 0..461.328 liên tục,
  không thiếu, không trùng**.
- Mẫu đầu/cuối đúng định dạng
  `{"id", "contents": "<lhs> <rel> <rhs> at <YYYY-MM-DD>", "time": "<YYYY-MM-DD>"}`:
  dòng 0 `Abdul_Kalam Express_intent_to_engage_in_diplomatic_cooperation_(such_as_policy_support) Social_Worker_(India) at 2005-01-01`;
  dòng cuối 461328 `Xi_Jinping Make_statement China at 2015-12-31`.

### 1.2 Model e5-base-v2 (9 file) — KHỚP 9/9
- `sha256sum -c t0-data/evidence/e5-hashes.txt`: **cả 9 file đều OK**
  (config.json, model.safetensors 437.955.512 byte, tokenizer.json,
  tokenizer_config.json, vocab.txt, special_tokens_map.json, modules.json,
  sentence_bert_config.json, 1_Pooling/config.json).
- Không load/không chạy model trên VM này (chỉ kiểm hash + kích thước).

### 1.3 4 script T0 trong week1-prep/tkg-fixes/ — KHỚP
- `bash -n` OK cả 4: retrieval_launch.sh, build_index_e5.sh,
  train_grpo_tkg.sh, test_grpo_multitq_qwen.sh.
- Không sửa gì thêm trong phiên này (3 lỗi V1–V3 đã sửa ở phiên trước vẫn
  giữ nguyên — kiểm tra bằng `bash -n` lại sau khi đọc, không phát hiện
  lỗi mới).

### 1.4 docker-compose.minimal.yml — KHỚP
- `yaml.safe_load` parse thành công. Services: neo4j, qdrant, opensearch,
  mongo, redis, ollama (mặc định) + workspace (profile `workspace`).
- Tổng tài nguyên 6 service mặc định: limits **23,00 GB** / reservations
  **5,75 GB** — khớp README.
- Biến `${VAR}`: **11 biến có giá trị mặc định (`:-...`) trong code đang
  hoạt động** (NEO4J/QDRANT/OPENSEARCH/MONGO/REDIS/OLLAMA_VOLUME,
  EXTERNAL_DATASETS_PATH, EXTERNAL_SRC_PATH, INTERNAL_SRC_PATH,
  EXTERNAL_MODELS_PATH, INTERNAL_MODELS_PATH), **0 biến không có default**.
  Ghi chú phương pháp: lần grep đầu đếm được 13 tên vì 2 tên
  (OLLAMA_DEVICE_ID, WORKSPACE_DEVICE_ID) chỉ xuất hiện trong dòng
  COMMENT (dòng 164, 207 — `device_ids` đã comment); số 11 biến đang hoạt
  động của phiên kiểm chứng trước là ĐÚNG, không cần sửa. Lần kiểm tra đầu
  phiên này bằng regex Python trong shell double-quote đã trả rỗng do lỗi
  escape `$` của bash — đã kiểm lại bằng `grep -oE`, kết quả trên là đúng.

### 1.5 Dữ liệu MULTITQ (3 file JSON) — KHỚP HASH, ĐÍNH CHÍNH SỐ ĐẾM
- `sha256sum` tính lại khớp đúng cả 3 file với `week1-prep/evidence/multitq-hashes.txt`
  và README (train 89ce10b4…, dev ad0dfe7c…, test d9bf3bf2…; kích thước
  136.586.564 / 20.317.458 / 19.266.816 byte).
  Lưu ý: file `multitq-hashes.txt` dùng định dạng tự đặt
  (`tên kích_thước hash OK`), KHÔNG phải định dạng `sha256sum -c` nên lệnh
  `sha256sum -c` báo "no properly formatted checksum lines" — đó là lỗi
  định dạng file ghi chú, không phải lỗi dữ liệu. Đã kiểm bằng cách tính
  hash trực tiếp và đối chiếu tay.
- **ĐÍNH CHÍNH (C1): số bản ghi test.json là 54.584, KHÔNG phải 54.484.**
  Đếm lại bằng parser JSON: train 386.787, dev 57.979, test **54.584** —
  tổng **499.350** bản ghi (không phải 499.250). Con số 54.484/499.250 trong
  `verification-2026-11-22.md` §2.2 và README là sai (lệch đúng 100, khả
  năng cao là lỗi ghi tay khi đếm). Kích thước file và SHA-256 không đổi,
  dữ liệu không thay đổi — chỉ sửa số đếm. Các bảng phân tầng Tier A trong
  phiên này dùng số đúng 54.584 (xem `t0-data/tier-a-eval-harness-DRAFT.py`).
  Cần sửa lại 2 chỗ đã ghi sai khi có dịp: `verification-2026-11-22.md`
  §2.2 ("test.json: 54.484", "Tổng 499.250 câu hỏi") và README mục (c)
  — ghi chú ở đây để P0/T0 không dùng số cũ.

### 1.6 Kết luận kiểm chứng
- Mọi artifact đã chuẩn bị đều KHỚP với bằng chứng đã ghi, trừ 1 đính
  chính số đếm (C1, không ảnh hưởng dữ liệu) và 1 ghi chú định dạng file
  hash (không ảnh hưởng dữ liệu). Không phát hiện artifact nào hỏng, thiếu
  hay sai nội dung trong phiên này.

## 2. Bản nháp eval harness Tier A — ĐÃ VIẾT (CHƯA CHẠY)
- File: `t0-data/tier-a-eval-harness-DRAFT.py` (code gốc viết mới cho T0,
  không sao chép từ repo).
- Căn cứ DUY NHẤT (đọc text): `tkg-repo/instruction.txt` (vòng lặp
  think→plan→search→observation→answer, 9 hàm), `tkg-repo/retriever/tkg_retriever_sever.py`
  (API `POST /retrieve_time_batch`, cổng 8000, mode `specific/before/after/between/time`),
  và định dạng `multitq/test.json` (54.584 câu, 7 trường).
- Mẫu 200 câu phân tầng theo `qtype` (tỉ lệ đúng test.json): equal 63,
  before_after 41, first_last 38, after_first 23, before_last 23,
  equal_multi 12; seed 42, deterministic.
- Mọi điểm chưa chắc chắn đều ghi rõ trong file là GIẢ ĐỊNH CẦN KIỂM CHỨNG
  Ở T0 (A1–A8: cách ghép prompt, backend gọi LLM, định dạng observation,
  cách chuẩn hóa đáp án cho Hits@1, xử lý qlabel Multiple, giới hạn
  B_max=8 vòng, topk=15, temperature 0.0) — không viết như thể đã chắc.
- Harness CHƯA CHẠY (cần GPU + model + index đã build); T0 kiểm chứng các
  giả định với `llm_agent/generation_tkg.py` rồi mới chạy.

## 3. Dữ liệu HotpotQA cho P2 — ĐÃ TẢI ĐỦ
- 3 file còn lại của thư mục `hotpotqa_distractor_validation` (dataset
  `dzigen/PAI-2_PreprocessedBenchmarks`), kích thước khớp đúng API
  (`evidence/04-hf-tree-hotpotqa.json`):
  relevant_contexts.csv 1.752.262 byte, stats.json 292 byte,
  tmp_hotpotqa_cntx.csv 6.333.869 byte. Lưu tại `hotpotqa-full/`.
- SHA-256: xem `week1-prep/evidence/hotpotqa-full-hashes.txt` (gồm cả
  `hotpotqa_qa_pairs.csv` đã tải từ trước, 232.177 byte — không tải lại).
- Ghi chú phân tích dữ liệu: xem `week1-prep/p2-data-note.md` — 100 câu đầu
  lấy từ `qa_pairs.csv`, tài liệu cần nạp là 200 context trong
  `relevant_contexts.csv`; file `tmp_hotpotqa_cntx.csv` là pool đầy đủ
  (13.783 context / 7.405 câu), không cần cho P2.

## 4. Checklist sẵn sàng — ĐÃ VIẾT
- File: `week1-prep/READY-CHECKLIST.md` — trạng thái từng pha (P0, P1, P2,
  P3, T0, Tier A, Tier B, tuần 5): SẴN SÀNG / CHỜ (ghi rõ chờ cái gì) kèm
  đường dẫn file/draft tương ứng.

## Còn lại — chỉ làm được khi có máy cá nhân, GPU miễn phí, hoặc tới ngày bắt đầu
- **P0 (28/11–4/12):** checkout/diff commit `82bf3ac` vs `fb65119`; dựng
  stack tối thiểu (`docker-compose.minimal.yml`); `ollama pull qwen2.5:7b`;
  ghi digest image thực tế — cần máy cá nhân (cấu hình PENDING, hỏi Triệu sau).
- **P1 (28/11–4/12):** khói thử 20 tài liệu / 20 câu trên stack P0 — cần máy cá nhân.
- **P2–P3 (5–11/12):** 100 câu HotpotQA + ablation — cần máy cá nhân; dữ liệu
  đã đủ (xem §3).
- **T0 (12–18/12):** copy corpus + model e5 + 4 script đã sửa lên máy chạy;
  điền PROJECT_ROOT; build index e5 (thử 1.000 dòng trước); chuyển JSON →
  parquet cho veRL; pin version môi trường; kiểm chứng 8 giả định của
  harness Tier A với `llm_agent/generation_tkg.py` — cần GPU miễn phí
  (Kaggle ưu tiên; Triệu xác minh số điện thoại trước tuần 3).
- **Tier A (12–18/12):** chạy harness draft trên 200 câu MULTITQ — cần GPU.
- **Tier B (19–25/12):** mini SFT+GRPO — cần GPU; quyết định ở Gate G3
  (quota Kaggle) sau Tier A.
- **Tuần 5 (26/12–1/1, tùy chọn):** mini KGC DE-RotatE-sinc — cần GPU/CPU
  miễn phí; số liệu luận án chỉ dùng sau khi hỏi tác giả (Gate G4).
- Không còn việc chuẩn bị nào làm được trên VM này mà không cần máy/GPU.
