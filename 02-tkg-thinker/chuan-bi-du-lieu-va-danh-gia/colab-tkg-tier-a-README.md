# Notebook Colab — TKG-Thinker Tier A (đánh giá mô hình nền)

File notebook: [`colab-tkg-tier-a.ipynb`](sandbox://workspace/goals/graduation-thesis-supervisor-search/hidden_files/prep-2026-11-22/t0-data/colab-tkg-tier-a.ipynb)
Ngày viết: 23/11/2026. Trạng thái: **chưa từng chạy** (viết trên VM không có GPU; mọi kiểm chứng dưới đây đều là kiểm chứng tĩnh). Cập nhật 23/11/2026 ~10:11 +07 sau khi sửa lỗi đường dẫn (xem mục "Sửa lỗi đường dẫn" ngay dưới).

## Sửa lỗi đường dẫn (23/11/2026 ~10:11 +07)

**Lỗi phát hiện khi build bản Kaggle (bản Colab chưa từng chạy nên chưa lộ ra):** bản Colab đặt corpus ở `/content/data/multitq/corpus_full.jsonl` và model e5 ở `/content/models/e5-base-v2` (ngoài repo), trong khi 2 script đã sửa (`build_index_e5.sh`, `retrieval_launch.sh`) đọc corpus/model ở `$PROJECT_ROOT/data/...` và `$PROJECT_ROOT/model/...`. Nếu chạy, cell 21 (build index full) sẽ lỗi vì script không tìm thấy corpus và model.

**Cách sửa (cùng cách bản Kaggle đã làm):** dời corpus + index + model e5 vào trong repo — corpus ở `/content/TKG-Thinker/data/multitq/corpus_full.jsonl`, e5 ở `/content/TKG-Thinker/model/e5-base-v2`, index full ở `/content/TKG-Thinker/data/multitq/index_full/e5/e5_Flat.index`.

**Cell đã đổi (5 cell, còn lại giữ nguyên):**

| Cell | Đổi gì |
|---|---|
| 0 (markdown giới thiệu) | Thêm ghi chú lỗi + cách sửa |
| 15 (build corpus) | `CORPUS` → trong repo; thêm `os.makedirs(...)`; thêm ghi chú LƯU Ý; sửa ghi chú cuối |
| 18 (tải e5) | `E5_DIR` → trong repo; thêm ghi chú vị trí đúng cho 2 script đọc |
| 20 (index thử) | Đọc corpus nguồn + `--model_path` từ trong repo (3 chỗ e5); thêm `os.makedirs(...)` cho trial corpus |
| 21 (index full) | `FULL_INDEX`/`CORPUS_COPY` → trong repo; thêm helper `_check_index`; thêm bước dọn 2 file embeddings (2,83 GB) chạy cả khi SKIP (như bản Kaggle) |

**Không đổi:** Dataset.zip + file KG text vẫn ở `/content/data/` (build_corpus.py nhận `--kg-dir` tường minh); `test.json` vẫn ở `/content/data/multitq/` (harness nhận `--test-json` tường minh); model Qwen vẫn ở `/content/models/` (harness nhận `--model-path` tường minh); index thử vẫn ở `/content/data/multitq/index_trial/` (gọi `index_builder.py` trực tiếp với đường dẫn tường minh). 5 file nhúng nguyên văn không đổi; các giá trị kỳ vọng (SHA-256, 461.329 dòng, mẫu 200 câu, seed 42, topk 15, max_turns 8, greedy, metric subset check) không đổi.

**Kiểm chứng tĩnh sau khi sửa (23/11/2026 ~10:12 +07, trên VM, không chạy code):** `nbformat.validate` OK, 31 cell, id duy nhất; chỉ 5 cell trên đổi, 26 cell còn lại giống hệt bản gốc; 5 file nhúng byte-identical với file gốc trên VM; `py_compile` OK (harness + build_corpus); `bash -n` OK cả 4 script shell; không còn đường dẫn corpus/e5 cũ ngoài repo trong các cell code; không có `/home/hatch`, không nhắc tới Modal. Script biến đổi: `/tmp/fix_colab_paths.py`; script kiểm chứng: `/tmp/verify_colab_fix.py`; bản gốc trước khi sửa lưu ở `/tmp/colab-tkg-tier-a-orig-20261123.ipynb`.

## Notebook làm gì

Đánh giá mô hình nền **Qwen2.5-7B-Instruct (chưa huấn luyện, load 8-bit)** trên **200 câu MULTITQ** theo đúng vòng lặp agent của TKG-Thinker (think → plan → search → observation → answer), qua retriever server e5 + FAISS chạy local trên cùng GPU. Kết quả là điểm xuất phát trước Tier B (mini SFT+GRPO).

**Đây là EVALUATION-ONLY, KHÔNG phải tái hiện TKG-Thinker.** Bài báo dùng SFT + GRPO trên 8× A800-80GB; ở đây chỉ đo mô hình nền ở 8-bit trên 1 GPU T4 miễn phí. Không được ghi "tái hiện TKG-Thinker" từ kết quả này.

Các bước trong notebook (31 cell, chạy lần lượt từ trên xuống):

| # | Bước | Việc chính |
|---|---|---|
| 0 | Kiểm tra môi trường | `nvidia-smi`, RAM, đĩa, torch/CUDA — fail nhanh nếu không có GPU |
| 1 | Cài đặt | `faiss-gpu transformers accelerate bitsandbytes sentencepiece datasets huggingface_hub uvicorn fastapi requests` + ghi version thực tế vào `logs/versions.txt` |
| 2 | Clone + script đã sửa | Clone `carryTatum/TKG-Thinker` (HEAD `dde197c`), sao lưu 3 script gốc, nhúng nguyên văn 4 script đã sửa, chỉ điền `PROJECT_ROOT=/content/TKG-Thinker` |
| 3 | Dữ liệu | Tải `Dataset.zip` (kiểm size + SHA-256) → giải nén file KG text → chạy `build_corpus.py` → kiểm corpus 461.329 dòng + SHA-256; tải `test.json` |
| 4 | Model e5 | Tải `intfloat/e5-base-v2` (9 file, ~439 MB), kiểm đủ file + kích thước |
| 5 | Build index | Thử trên 1.000 dòng (batch 128, kiểm `ntotal`/`dim` + tìm kiếm thử), rồi build full 461.329 dòng bằng đúng `build_index_e5.sh` đã sửa |
| 6 | Retriever server | Chạy `retrieval_launch.sh` đã sửa (nền, cổng 8000), chờ `/health`, test 1 truy vấn thật |
| 7 | Qwen 7B | Tải `Qwen/Qwen2.5-7B-Instruct` (~15 GB), load 8-bit, smoke test 1 câu trả lời ngắn |
| 8 | Harness Tier A | Chạy `tier_a_harness.py` trên 200 câu phân tầng (seed 42, topk 15, max 8 lượt search, greedy) |
| 9 | Tải kết quả | Nén `tier-a-results/` + `logs/` rồi `files.download` |

## Thời gian ước tính (T4 Colab miễn phí)

| Bước | Ước tính | Ghi chú |
|---|---|---|
| 0. Env check | ~1 phút | |
| 1. pip install | ~5–10 phút (lần đầu); ~1 phút (chạy lại) | Chủ yếu là `faiss-gpu` + `bitsandbytes` |
| 2. Clone + script | ~1–2 phút | |
| 3. Dữ liệu + corpus | ~3–5 phút | Build corpus là xử lý text 461k dòng, nhanh |
| 4. e5 download | ~1–2 phút | 439 MB |
| 5. Index thử | ~2–4 phút | Load model + encode 1.000 dòng |
| 5. Index full | **~60–120 phút** | Bước nặng nhất: encode 461.329 docs, batch 512, e5-base trên T4 |
| 6. Retriever server | ~2–4 phút | Load e5 + index + corpus |
| 7. Qwen download + load | ~5–15 phút tải + ~2–4 phút load | 15 GB; tốc độ tải Colab thường nhanh |
| 8. Harness 200 câu | **~2–3,5 giờ** | Chạy tuần tự, tối đa 9 lần sinh/câu, 8-bit ~15–25 token/s; in tiến độ mỗi 20 câu |
| 9. Download | ~2–5 phút | |
| **Tổng cộng** | **~4–6,5 giờ** | Vừa trong giới hạn phiên Colab 12 giờ, còn dư cho 1 lần chạy lại bước nặng nhất |

Các con số trên là ước tính từ thông số phần cứng (T4 16 GB) và kích thước dữ liệu, **chưa đo thực tế** — ghi lại thời gian thật từng bước khi chạy để hiệu chỉnh cho Tier B.

## Checkpoint để resume (mất kết nối thì chạy tiếp, không làm lại)

| Bước | Checkpoint (file tồn tại → bỏ qua) | Cách resume |
|---|---|---|
| Clone | `/content/TKG-Thinker/.git` | Chạy lại cell clone — tự bỏ qua |
| Script đã sửa | File script + `scripts/original_backup/` | Chạy lại các cell `%%writefile` (ghi đè giống hệt) |
| Dataset.zip | Size 40.523.681 + SHA-256 khớp | Chạy lại cell tải — tự bỏ qua |
| corpus_full.jsonl | 461.329 dòng + SHA-256 khớp | Chạy lại cell build — tự bỏ qua (file cũ sai hash sẽ bị build lại) |
| test.json | Size 19.266.816 + SHA-256 khớp | Chạy lại cell tải — tự bỏ qua |
| e5-base-v2 | Đủ 9 file + kích thước khớp | `snapshot_download` tự bỏ qua file đã có |
| Index thử | `index_trial/e5/e5_Flat.index` | Chạy lại cell — tự bỏ qua |
| Index full | `index_full/e5/e5_Flat.index` với `ntotal == 461329` | Chạy lại cell — tự bỏ qua |
| Retriever server | `GET /health` trả `{"status": "ok"}` | Chạy lại cell — tự bỏ qua nếu server còn chạy |
| Qwen | `config.json` + file `model-*.safetensors` | `snapshot_download` tự bỏ qua; cell load model chạy lại trong bộ nhớ (bình thường) |
| Harness 200 câu | `tier-a-results/results.jsonl` (cờ `--resume`) | Chạy lại cell — bỏ qua các `quid` đã có, ghi nối tiếp |

**Lưu ý:** mọi file trong `/content` sẽ **bị xóa khi phiên Colab kết thúc**. Sau khi harness xong, tải `tier-a-results.tar.gz` về ngay (cell 9).

## Rủi ro đã biết

1. **Colab không đảm bảo có GPU.** Lúc cao điểm có thể chỉ cấp runtime CPU → cell 0 fail nhanh với thông báo rõ ràng; xin runtime mới (Runtime → Change runtime type → T4 GPU) rồi chạy lại từ đầu.
2. **Giới hạn phiên 12 giờ; ngắt khi idle ~90 phút.** Tổng thời gian ước tính 4–6,5 giờ là vừa, nhưng phải **giữ tab trình duyệt mở** suốt quá trình (gói miễn phí dừng chạy khi đóng tab). Các cell dài đều in tiến độ thường xuyên (tqdm khi build index, log mỗi 20 câu khi đánh giá) nên phiên không bị tính là idle trong lúc chạy.
3. **`faiss-gpu` có thể lỗi wheel/CUDA** tùy phiên bản CUDA của Colab. Cell cài đặt kiểm tra import ngay sau khi cài. Phương án dự phòng: `pip install faiss-cpu` rồi chạy retriever **không** dùng `--faiss_gpu` (sửa 1 cờ trong `retrieval_launch.sh`); build index không bị ảnh hưởng vì script build không dùng `--faiss_gpu`.
4. **VRAM chật:** Qwen 8-bit ~7,5 GB + retriever server ~2–2,5 GB (e5 fp16 + index FAISS trên GPU 1,4 GB + bộ nhớ tạm 1 GB) ≈ 10–11 GB trên 15–16 GB. Nếu OOM khi đánh giá: khởi động lại server **không** có `--faiss_gpu` (index chạy trên CPU, chậm hơn nhưng giải phóng ~2,4 GB VRAM).
5. **`bitsandbytes` lệch version với torch** có thể làm `load_in_8bit` lỗi. Version thực tế ghi trong `logs/versions.txt` — kiểm tra file này đầu tiên khi gặp lỗi load model.
6. **`build_index_e5.sh` ghi `CUDA_VISIBLE_DEVICES=0,1`** (giữ nguyên từ bản sửa cho Kaggle T4 x2). Trên Colab chỉ có 1 GPU nên chỉ device 0 được dùng — vô hại, không cần sửa.
7. **Hash không khớp thì dừng lại, đừng bypass.** Mọi bước tải/build đều assert kích thước + SHA-256 kỳ vọng (Dataset.zip, corpus, test.json, 9 file e5). Nếu lệch: xóa file đó và chạy lại cell.
8. **A1 còn một phần chưa chắc:** prompt dùng chat template Qwen (system = `instruction.txt`, user = `"Question: ..."`) là tái dựng tốt nhất từ code repo (`rl_dataset.py:128-129`); cấu trúc message gốc trong parquet của tác giả không có trong repo. Nếu kết quả bất thường (tỉ lệ `parse_fail`/`no_answer` cao, model không ra đúng định dạng tag), thử lại với `--prompt-style plain` (text thuần, như bản DRAFT) và so sánh.

## Giả định A1–A8: đã giải quyết được gì

(Chi tiết đầy đủ + trích dẫn dòng code trong cell markdown "8. Harness Tier A" của notebook.)

| # | Trạng thái | Tóm tắt |
|---|---|---|
| A1 | **Giải quyết một phần** | Dùng chat template Qwen (system=instruction, user=`"Question: ..."`); cấu trúc message gốc không có trong repo → còn cờ `--prompt-style plain` dự phòng |
| A2 | **Giải quyết (độ lệch có chủ ý)** | Gốc dùng vLLM qua veRL; Tier A dùng transformers 8-bit (T4 không đủ VRAM cho vLLM + retriever) |
| A3 | **Giải quyết** | Observation theo `_passages2string`: `Doc {i}: {contents}`, mode time thêm `(Time: ...)`; DRAFT viết `[{index}]` là sai — đã sửa |
| A4 | **Giải quyết** | Lấy tag **đầu tiên** (`re.search`), parse `ast.literal_eval` rồi regex fallback, kiểm tra định dạng thời gian, `<plan>` hợp lệ, action sai → observation corrective; DRAFT lấy tag cuối là sai — đã sửa |
| A5 | **Giải quyết** | Metric chính = subset check của repo (`ray_trainer_tkg.py:527-612`); metric phụ = EM kiểu reward (`qa_em_format_tkg.py`); chuẩn hóa strip+lower của DRAFT chưa đủ — đã sửa |
| A6 | **Giải quyết** | Multiple: mọi item dự đoán phải nằm trong tập gold (ngữ nghĩa của chính repo; dự đoán thiếu 1 item vẫn tính đúng) |
| A7 | **Giải quyết** | Không xử lý riêng đáp án time; sai granularity (`"2010"` vs `"2010-01-01"`) = MISS |
| A8 | **Giải quyết** | 8 lượt search + 1 lần sinh cuối không search; 512 token/lượt; greedy (≈ temp 0.0 bài báo / 0.01 test script) |

**Kết quả: 7/8 giải quyết xong bằng code repo; A1 còn một phần chưa chắc.**

## Những gì KHÔNG được đổi

- **4 script đã sửa + `build_corpus.py` nhúng nguyên văn** trong notebook — chỉ được điền `PROJECT_ROOT` (cell sed đã làm). Muốn sửa gì thì sửa ở `week1-prep/tkg-fixes/` trên VM rồi build lại notebook, không sửa trực tiếp trong Colab.
- **Các giá trị kỳ vọng đã kiểm chứng:** Dataset.zip 40.523.681 byte / SHA-256 `0705705e…`; corpus 461.329 dòng / SHA-256 `8ea0fae8…`; test.json 19.266.816 byte / SHA-256 `d9bf3bf2…`; e5 đủ 9 file với kích thước trong notebook.
- **Thiết kế đánh giá:** mẫu 200 câu phân tầng (equal 63, before_after 41, first_last 38, after_first 23, before_last 23, equal_multi 12), seed 42, topk 15, max_turns 8, max_new_tokens 512, greedy. Đổi bất kỳ số nào cũng phải ghi rõ trong báo cáo vì làm mất tính so sánh.
- **Chấm điểm:** metric chính là subset check của repo; không được thay bằng EM "khớp bất kỳ gold nào" của bản DRAFT làm metric chính (nó cho MISS sai với đáp án nhiều item đúng).
- **Không chạy `train_grpo_tkg.sh` / `test_grpo_multitq_qwen.sh` ở Tier A** — hai file này chỉ có mặt trong repo để chuẩn bị cho Tier B (cần checkpoint sau huấn luyện).
- **Không ghi "tái hiện TKG-Thinker"** từ kết quả Tier A; không dùng Modal; không dùng API trả phí.

## Kiểm chứng đã làm trên notebook này (tĩnh, chưa chạy)

- `nbformat.validate`: OK, 31 cell, id duy nhất.
- 5 file nhúng nguyên văn (`retrieval_launch.sh`, `build_index_e5.sh`, `train_grpo_tkg.sh`, `test_grpo_multitq_qwen.sh`, `build_corpus.py`) **byte-identical** với file gốc trên VM (so bằng diff).
- `py_compile` OK cho `tier_a_harness.py` + `build_corpus.py` trích từ notebook; `bash -n` OK cho cả 4 script shell.
- Notebook tự chứa (self-contained): không trỏ tới bất kỳ đường dẫn `/home/hatch` nào trên VM; mọi dữ liệu/model đều tải lại từ nguồn công khai trong notebook.
- Không nhắc tới Modal; không có bước tốn tiền.
- Sau khi sửa lỗi đường dẫn 23/11/2026 ~10:11, notebook được kiểm chứng lại toàn bộ (xem mục "Sửa lỗi đường dẫn" ở trên) — tất cả các mục trên vẫn PASS, cộng thêm: chỉ 5 cell đổi, 26 cell còn lại giống hệt bản gốc.

## File kết quả sau khi chạy (lưu lại)

- `tier-a-results/summary.json` — Hits@1 tổng + theo `qtype`/`answer_type`/`time_level`, số lượt search trung bình, `status_counts`.
- `tier-a-results/results.jsonl` — 1 dòng/câu (quid, câu hỏi, gold, dự đoán, hit, status, số lượt search).
- `tier-a-results/traces.jsonl` — 5 trace mẫu đầy đủ (prompt + từng lượt sinh + observation).
- `logs/retriever.log` — log server retriever; `logs/versions.txt` — version thư viện thực tế đã cài.

## Sửa 24/11/2026 (v1.3, đồng bộ với bản Kaggle)

- Version #3 Kaggle lỗi sau 434,6 giây: transformers 5.20.2 bỏ kwarg
  `load_in_8bit` (`TypeError` ở cell load Qwen). Đã sửa cả 2 chỗ load Qwen
  (cell-26 smoke test và cell-28 harness) sang
  `BitsAndBytesConfig(load_in_8bit=True)` + `dtype`. Kiểm chứng tĩnh:
  nbformat.validate OK, chỉ 3 cell đổi (0, 25, 27). Bản Colab chưa từng chạy
  nên lỗi này chưa lộ ra ở đó; sửa trước để khỏi gặp lại.

## Sửa 25/11/2026 (v1.5, đồng bộ với bản Kaggle)

- Version #5 Kaggle lỗi CUDA out-of-memory ở cell harness sau 733,7 giây:
  Qwen 8-bit bị load 2 lần (kernel sau smoke test + tiến trình harness) cộng
  server retriever giữ ~2,4 GB trên GPU. Đã sửa cả 2 chỗ như bản Kaggle:
  giải phóng Qwen sau smoke test, index FAISS chạy CPU (bỏ `--faiss_gpu`),
  cell harness báo lỗi thật. Kiểm chứng tĩnh: nbformat.validate OK, chỉ 4
  cell đổi (0, 7, 25, 28).

## Sửa 25/11/2026 (v1.6, đồng bộ với bản Kaggle)

- Version #6 Kaggle lỗi CUDA out-of-memory ở câu thứ 30 (đã xong 29/200 câu,
  4 hits). Đã sửa như bản Kaggle: Qwen 4-bit NF4 (cả smoke test lẫn harness),
  expandable_segments cho tiến trình harness, in tiến độ từng câu. Kiểm chứng
  tĩnh: nbformat.validate OK, chỉ 4 cell đổi (0, 25, 27, 28).
