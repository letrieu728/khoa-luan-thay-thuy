# Chuẩn bị trước cho Tuần 1–3 (week1-prep) — README

Ngày làm: 22/11/2026, buổi tối (+07), chạy nền trong tuần thi. Toàn bộ $0, không GPU,
không tốn tiền, không dùng Modal, không hỏi người dùng.
Dựa trên: `prep-2026-11-22/phase0-readiness.md` (Giai đoạn 0, xong tối 22/11) và việc đọc
trực tiếp các file trong 2 bản clone (`personalai-repo/` HEAD fb65119,
`tkg-repo/` HEAD dde197c). Mọi file ở đây là **BẢN NHÁP, chưa từng chạy** — P0/T0 phải
kiểm chứng trước khi dùng.

## Đã chuẩn bị được gì

### (a) Stack tối thiểu PersonalAI cho P0 — `personalai-minimal-stack/`

| File | Nội dung |
|---|---|
| `docker-compose.minimal.yml` | 6 service: neo4j, qdrant, opensearch, mongo, redis, ollama. Tổng limits 23 GB / reservations 5,75 GB (file gốc: 15 service, 184 GB / 100 GB). Mọi biến `${VAR}` đều có giá trị mặc định nên chạy được ngay cả khi thiếu `.env`. Không đặt trước GPU. Service `workspace` nằm trong profile `workspace` (tùy chọn, build từ Dockerfile thay vì pull ảnh cá nhân). |
| `.env.example` | Mẫu biến volume/GPU + bảng ánh xạ cổng code mặc định. |
| `P0-minimal-stack.md` | Ghi chú đầy đủ: căn cứ đã đọc, service giữ/bỏ (bỏ cái gì, mất cái gì), xử lý 6 điểm đã biết của file gốc (thiếu `.env`, 3 image cá nhân, 2 service bắt buộc GPU, image không pin, Neo4j Enterprise), phương án dự phòng driver in-memory, checklist kiểm chứng P0, câu hỏi mở. |

Điểm mới phát hiện khi đọc code (không có trong Giai đoạn 0): file
`notebooks/kg_building/docker-compose.yaml` của chính tác giả cũng chỉ dùng 9 service
(neo4j, mongo, qdrant, redis, opensearch, ollama, workspace + 2 UI) — bằng chứng tác giả
tự dùng tập con, không dùng đủ 15 service. File `kgconn_params.yaml` xác nhận vendor
pipeline chọn: neo4j / qdrant dense / opensearch BM25 / mongo KV / redis KV / sqlite stats.

### (b) Bản nháp sửa 5 lỗi repo TKG-Thinker cho T0 — `tkg-fixes/`

| File | Nội dung |
|---|---|
| `retrieval_launch.sh` | Sửa Bug 1: `tkg_retriever.py` → `tkg_retriever_sever.py`. Còn lại giữ nguyên. |
| `build_index_e5.sh` | MỚI, sửa Bug 3: chép từ `build_index_bge.sh`, đổi sang e5 (model e5-base-v2, thư mục `index_full/e5`, pooling mean, CUDA 0,1). Cuối script copy corpus sang `index_full/` để khớp launch script (sửa Bug 2). |
| `train_grpo_tkg.sh` | Sửa Bug 4: model Qwen2.5-7B-Instruct (theo bài báo), topk 15, logger console (đã kiểm chứng hợp lệ: `verl/trainer/config/ppo_trainer.yaml` dòng 170), cấu hình 1 GPU + batch size giảm cho T4 16GB. Mọi lệch bài báo ghi rõ là độ lệch có chủ ý. |
| `test_grpo_multitq_qwen.sh` | Sửa Bug 5: điền checkpoint thật + tên experiment; 1 GPU + logger console + batch size nhỏ như train. |
| `T0-fixes.md` | Giải thích từng sửa chữa với trích dẫn file/dòng gốc, bảng giá trị batch size đã đổi, phần giữ nguyên, và 8 việc còn lại ở T0. |

### (c) Dữ liệu MULTITQ — `prep-2026-11-22/multitq/`

Đã tải đủ 3 file từ HuggingFace `chenziyang/MultiTQ`, kích thước khớp đúng API,
SHA-256 đã ghi:

| File | Kích thước | SHA-256 |
|---|---|---|
| train.json | 136.586.564 byte | 89ce10b4a1ca9b53b75a1a8d6935e70d8381457cfa36dfe92a51f483ebd3a044 |
| dev.json | 20.317.458 byte | ad0dfe7c94dfdd7c00b4df22896d8cb3df3b860f1e5e10cd1ae110ab9791bbb7 |
| test.json | 19.266.816 byte | d9bf3bf23b489ecc76c7940510c718260a42350d934a6edc1c1c7efcd5238fee |

Tổng ~169 MB. Tải thành công ngay lần đầu, không cần retry. Giấy phép: không khai báo
ở cả 2 nguồn — ghi rõ nguồn khi công bố kết quả.

### (d) Bằng chứng — `week1-prep/evidence/`

`session-log.md` (nhật ký phiên làm việc, tuân thủ §0), `download-multitq.sh` (script tải),
`multitq-download.log` (log tải), `multitq-hashes.txt` (hash 3 file JSON).

## Còn lại cho P0 (Tuần 1, 28/11–4/12)

1. Checkout commit đã chọn (pin `82bf3ac` hoặc giữ `fb65119`) và diff 3 file
   (`deployment/docker-compose.yaml`, `notebooks/kg_building/docker-compose.yaml`,
   `kgconn_params.yaml`) — bản nháp đọc từ `fb65119`, mục tiêu là `82bf3ac`
   (xem `P0-minimal-stack.md` §2).
2. Copy `docker-compose.minimal.yml` + `.env.example` vào `personalai-repo/deployment/`,
   chạy `up -d`, kiểm tra từng service + `ollama pull qwen2.5:7b` (checklist §8).
3. Ghi lại digest image thực tế sau lần pull đầu; thử Neo4j Community nếu muốn tránh
   Enterprise (chưa kiểm chứng).
4. Sửa cổng trong `kgconn_params.yaml` của lần chạy về đúng cổng của stack tối thiểu.

## Còn lại cho T0 (Tuần 3, 12–18/12)

1. Sao lưu 3 script gốc, copy 4 script đã sửa vào `tkg-repo/scripts/`.
2. Tải model e5 — XONG 22/11 tối: repo id `intfloat/e5-base-v2` đã xác nhận
   (1.015.167 lượt tải), 9 file (~439 MB) đã tải về
   `prep-2026-11-22/t0-data/e5-base-v2/` kèm SHA-256
   (`t0-data/evidence/e5-hashes.txt`); ở T0 chỉ copy vào
   `$PROJECT_ROOT/model/e5-base-v2`, không tải lại.
3. Dựng `data/multitq/corpus_full.jsonl` — ĐÃ BUILD XONG 22/11 tối (xem mục mới
   cuối file): 461.329 dòng, 56.297.740 byte, SHA-256 đã ghi; còn lại ở T0 là
   copy file vào `data/multitq/` (và `data/multitq/index_full/`). Chuyển JSON →
   parquet (`train.parquet`, `test.parquet`) cho veRL vẫn là việc T0.
4. Điền `PROJECT_ROOT` trong cả 4 script; chạy thử build index trên tập con nhỏ trước.
5. Điền lại `BASE_MODEL` trong test script sau Tier B; pin version môi trường.
6. Kiểm chứng `total_training_steps=400` trong test script (val_only) và logger console.

## Câu hỏi mở

- **Cấu hình máy cá nhân** (RAM/GPU/OS/Docker Desktop?) — PENDING, hỏi Triệu sau
  (quyết 22/11 20:25). Quyết định RAM limit cuối cùng của stack tối thiểu và có dùng
  GPU không. Không chặn Tier A/B (chạy trên Kaggle/Colab).
- **Xác minh số điện thoại Kaggle** để mở GPU — Triệu làm trước tuần 3 (5 phút, một lần).
- File compose ở commit `82bf3ac` có đúng 14 service như lần đếm 12/11 không — chỉ biết
  sau khi diff ở P0.
- HF repo id chính xác của model e5-base-v2 — ĐÃ XÁC NHẬN 22/11 tối:
  `intfloat/e5-base-v2`, đã tải xong 9 file về `t0-data/e5-base-v2/`.
- Điều khoản dùng Neo4j Enterprise cho khóa luận sinh viên — chưa kiểm chứng.
- GRPO full-parameter 7B trên 1 GPU T4 16GB có OOM không — chỉ biết khi chạy thử ở T0;
  phương án dự phòng: 2 GPU Kaggle, hoặc chỉ làm SFT-LoRA.

## Kiểm chứng và chuẩn bị thêm — phiên 22/11 tối (22:00+, xem chi tiết tại `week1-prep/evidence/verification-2026-11-22.md`)

- **Kiểm chứng bản nháp — ĐÚNG, đã sửa 3 lỗi nhỏ:** `docker-compose.minimal.yml`
  parse YAML hợp lệ, 7 service, tổng limits 23 GB / reservations 5,75 GB, mọi
  biến `${VAR}` đều có default; `bash -n` OK cả 4 script T0; diff từng draft với
  file gốc chỉ ra đúng các sửa chữa đã ghi; số dòng trích dẫn trong T0-fixes.md
  kiểm chứng đúng hết; `logger=['console']` hợp lệ (ppo_trainer.yaml:170);
  launch script khớp argparse của `tkg_retriever_sever.py` (dòng 527–532) và
  cổng uvicorn 8000. Đã sửa: (V1) wording `--pooling_method mean` trong
  T0-fixes.md và `build_index_e5.sh` (giá trị này đã có sẵn trong script BGE gốc,
  không phải điểm đổi); (V2) đường dẫn trích dẫn cổng mặc định trong
  P0-minimal-stack.md thành `src/db_drivers/*/connectors/configs.py`; (V3) dời
  `export CUDA_VISIBLE_DEVICES=0` lên trước khối echo trong train/test draft.
- **Corpus — ĐỊNH DẠNG ĐÃ XÁC ĐỊNH, CHƯA BUILD ĐƯỢC:** mỗi dòng
  `{"id", "contents": "<lhs> <rel> <rhs> at <YYYY-MM-DD>", "time": "<YYYY-MM-DD>"}`,
  sắp xếp theo thời gian tăng dần (bắt buộc — retriever dùng binary search cho
  bộ lọc thời gian). Script build `t0-data/build_corpus.py` đã viết sẵn và kiểm
  thử đạt trên dữ liệu giả lập. BLOCKER: 3 file JSON đã tải chỉ chứa câu hỏi,
  không có sự kiện; cần tải `data/Dataset.zip` (czy1999/MultiTQ, ~40,5 MB) ở T0.
- **Model e5 — ĐÃ TẢI XONG:** 9 file, ~439 MB, tại `t0-data/e5-base-v2/`
  (model.safetensors 437.955.512 byte, SHA-256 đã ghi).
- **Commit PersonalAI `82bf3ac` — CÒN TỒN TẠI** (GitHub API):
  `82bf3ace9c2bf06013d1af4034abaef7ac1fc442`, 2026-10-12T20:48:23Z,
  "Update README.md" — P0 có thể pin.
- Ghi chú: trong phiên này một kết quả `exec` chứa code lấy từ internet đã kích
  hoạt cảnh báo execution-risk của hệ thống; không chạy/sao chép nội dung đó,
  chỉ dùng sự kiện đọc được; script build corpus là code gốc viết mới; file
  model chỉ tải dạng dữ liệu, không load/chạy trên VM.

## Corpus retriever T0 — ĐÃ BUILD XONG (phiên 22/11 tối, ~21:20+07, xem bằng chứng tại `t0-data/evidence/`)

### Dataset.zip — đã tải và kiểm chứng
- GitHub API (HTTP 200): `data/Dataset.zip` trong repo `czy1999/MultiTQ` (main),
  kích thước 40.523.681 byte, git blob SHA `a3f6abb8447f4d20e3de3a14cba9ef78cf8c47f8`
  (SHA-1 của blob, không phải SHA-256). Bằng chứng: `dataset-zip-api.json`,
  `dataset-zip-api.log`.
- Tải về `t0-data/Dataset.zip`: lần 1 lỗi thoáng qua (curl 52 Empty reply sau
  ~10 phút, 0 byte); kiểm tra lại HEAD trả 200 nên tải lại lần 2, xong trong ~2
  giây, kích thước khớp đúng 40.523.681 byte, SHA-256
  `0705705ee7acae36f29fbe64775ff8519eb24095c330727831caa5f710421126`. Chi tiết các
  lần tải + nguồn thay thế đã thăm dò: `dataset-zip-download-notes.md`.
- Layout thực tế trong zip (23 file, 307 MB khi giải nén) — đính chính giả định
  cũ: các file KG nằm TRỰC TIẾP dưới `MultiTQ/kg/` (`train.txt` / `valid.txt` /
  `test.txt` / `full.txt` + `entity2id.json` / `relation2id.json` / `ts2id.json` /
  `statistics.yaml`), KHÔNG có thư mục `enhanced_kg_new/` như phiên trước đoán.
  Không có file code nào trong zip (0 file .py/.sh/.ipynb). Các file `.pickle`
  trong `tkbc_processed_data/` KHÔNG giải nén (rủi ro thực thi khi unpickle;
  không cần cho build corpus). Các file `questions/*.json` trong zip trùng đúng
  kích thước 3 file JSON đã tải từ HF nên không giải nén lại.
- Chỉ giải nén 8 file dữ liệu text vào `t0-data/multitq-kg/` (bằng chứng:
  `dataset-zip-listing.txt`, `dataset-zip-extract.log`,
  `dataset-zip-code-files.txt`).

### Định dạng file KG — khớp đúng script build, không cần sửa script
- Kiểm tra toàn bộ dòng bằng awk: train.txt 322.958 dòng, valid.txt 69.224,
  test.txt 69.147 — tất cả đều đúng 4 cột tab-separated, ngày đều đúng định dạng
  YYYY-MM-DD (malformed 0, bad-date 0). `statistics.yaml` đối chiếu khớp: tổng
  461.329 facts; train 322.958 / valid 69.224 / test 69.147. Bằng chứng:
  `kg-format-check.log`, `kg-format-check-full.log`.
- Lưu ý: `full.txt` (461.329 dòng) dùng CRLF nên cột ngày đọc ra kèm `\r` — file
  này không dùng trong build (script chỉ đọc train/valid/test), nên không sửa
  script; ai dùng `full.txt` sau này phải strip `\r` trước.
- Ba file theo thời gian rời rạc nhau (train 2005-01-01→2012-08-06, valid
  2012-08-07→2014-06-16, test 2014-06-17→2015-12-31) nên không có trùng lặp
  giữa các file.

### corpus_full.jsonl — ĐÃ BUILD XONG
- File: `t0-data/corpus_full.jsonl` — 461.329 dòng, 56.297.740 byte, SHA-256
  `8ea0fae8637051ef492192e177190dfaad837dd1c1fcf067a00862ca425225ce` (khớp file
  `.stats.json` do script ghi). Thống kê script: input 461.329, malformed 0,
  bad_date 0, duplicates 0.
- Kiểm chứng độc lập (chỉ dùng lệnh shell): số dòng + SHA-256 khớp; thời gian
  sắp xếp tăng dần (sort -c đạt), từ 2005-01-01 đến 2015-12-31; id liên tục
  0..461.328; cả 461.329 dòng đều chứa ` at YYYY-MM-DD` trong `contents`.
  5 dòng đầu/cuối đã xem mẫu, đúng định dạng
  `{"id", "contents": "<lhs> <rel> <rhs> at <date>", "time": "<date>"}`.
  Bằng chứng: `build-corpus-real.log`, `corpus-verification.log`,
  `corpus_full.jsonl.stats.json`.
- Script `build_corpus.py` KHÔNG cần sửa — định dạng thực tế khớp đúng kỳ vọng
  của script.

### Còn lại cho T0 (Tuần 3, 12–18/12) — cập nhật sau phiên này
1. Copy `t0-data/corpus_full.jsonl` vào `data/multitq/` (và
   `data/multitq/index_full/` theo script build index) trên máy chạy T0; copy
   `t0-data/e5-base-v2/` vào `$PROJECT_ROOT/model/e5-base-v2`.
2. Copy 4 script đã sửa trong `week1-prep/tkg-fixes/` vào `tkg-repo/scripts/`
   (sau khi sao lưu script gốc); điền `PROJECT_ROOT` trong cả 4 script.
3. Chạy thử build index trên tập con nhỏ (cắt corpus 1.000 dòng) rồi mới chạy full.
4. Chuyển train/test JSON → parquet cho veRL (đọc schema `main_ppo_tkg.py`).
5. Pin version môi trường ở T0; kiểm chứng `total_training_steps=400` (val_only).

### Còn lại chỉ làm được khi có máy cá nhân hoặc GPU miễn phí
- P0 (PersonalAI): toàn bộ pha chạy stack (Docker) + `ollama pull qwen2.5:7b` +
  P1/P2/P3 — cần máy cá nhân (cấu hình vẫn PENDING, hỏi Triệu sau) hoặc một VM
  có Docker; VM hiện tại không có Docker/GPU.
- T0/Tier A/Tier B: build index e5 (cần GPU), đánh giá 200 câu, huấn luyện mini
  — chạy trên Kaggle (ưu tiên, cần Triệu xác minh số điện thoại trước tuần 3)
  hoặc Colab dự phòng; không chạy được trên VM này.
- Việc đã xong hết mức có thể mà không cần máy/GPU: toàn bộ dữ liệu T0 (corpus +
  model e5 + script sửa + bản nháp P0) đã chuẩn bị xong và kiểm chứng xong.

## Kiểm chứng cuối + chuẩn bị cuối — phiên 22/11 tối (~21:20+07, xem chi tiết tại `week1-prep/evidence/final-verification-2026-11-22.md`)

- **Kiểm chứng độc lập toàn bộ artifact — KHỚP HẾT:** corpus 461.329 dòng /
  56.297.740 byte / SHA-256 `8ea0fae8…`, sắp xếp thời gian tăng dần,
  id 0..461.328 liên tục; model e5 9/9 file khớp hash; `bash -n` OK cả 4 script
  T0; compose tối thiểu parse YAML OK (7 service, limits 23,00 GB /
  reservations 5,75 GB, 11 biến `${VAR}` đều có default, 0 biến thiếu default);
  hash 3 file MULTITQ khớp.
- **Đính chính số đếm (C1):** test.json thực tế có **54.584** bản ghi (không
  phải 54.484), tổng MULTITQ **499.350** (không phải 499.250) — đã sửa trong
  `verification-2026-11-22.md` §2.2; kích thước file và SHA-256 không đổi.
- **Harness Tier A — ĐÃ VIẾT DẠNG DRAFT, CHƯA CHẠY:**
  `t0-data/tier-a-eval-harness-DRAFT.py` — đánh giá Qwen2.5-7B-Instruct trên
  200 câu MULTITQ phân tầng theo qtype (equal 63, before_after 41, first_last
  38, after_first 23, before_last 23, equal_multi 12; seed 42), vòng lặp
  think→plan→search→observation→answer theo `instruction.txt`, gọi retriever
  qua `POST /retrieve_time_batch` (cổng 8000). 8 giả định A1–A8 ghi rõ trong
  file, T0 kiểm chứng với `llm_agent/generation_tkg.py` rồi mới chạy.
- **Dữ liệu HotpotQA cho P2 — ĐÃ TẢI ĐỦ:** 3 file còn lại khớp đúng kích thước
  API, lưu tại `hotpotqa-full/` (relevant_contexts.csv 1.752.262 byte,
  stats.json 292 byte, tmp_hotpotqa_cntx.csv 6.333.869 byte); hash xem
  `week1-prep/evidence/hotpotqa-full-hashes.txt`. Ghi chú P2:
  `week1-prep/p2-data-note.md` — 100 câu đầu = 100 dòng đầu `qa_pairs.csv`,
  tài liệu cần nạp = 200 context trong `relevant_contexts.csv`; file tmp là
  pool đầy đủ (13.783 context / 7.405 câu), không cần cho P2.
- **Checklist sẵn sàng cuối:** `week1-prep/READY-CHECKLIST.md` — trạng thái
  từng pha (P0–P3, T0, Tier A/B, tuần 5) + việc của Triệu.
- **Không còn việc chuẩn bị nào làm được trên VM này mà không cần máy cá
  nhân / GPU miễn phí / tới ngày bắt đầu.** Việc tiếp theo: P0 từ 28/11
  (cần cấu hình máy — hỏi Triệu sau), T0/Tier A từ 12/12 (cần Triệu xác minh
  số điện thoại Kaggle trước tuần 3).
