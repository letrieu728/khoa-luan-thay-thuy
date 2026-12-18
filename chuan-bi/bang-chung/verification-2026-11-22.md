# Kiểm chứng bản nháp + chuẩn bị T0 — verification-2026-11-22

Ngày làm: 22/11/2026, buổi tối (+07), chạy nền. Toàn bộ $0, không GPU, không tốn
tiền, không dùng Modal, không hỏi người dùng.
Phạm vi: kiểm chứng lại các bản nháp trong `week1-prep/` (viết tối 22/11), chuẩn bị
dữ liệu T0 (corpus + model e5), kiểm tra commit PersonalAI `82bf3ac` qua GitHub API.
Phương pháp: chỉ đọc text (không chạy/thực thi/import bất kỳ file code nào trong
repo đã clone), đúng §0 của `phase0-readiness.md`.

Ghi chú về một cảnh báo an ninh trong phiên này: một kết quả `exec` chứa code lấy
từ internet (file `process_icews.py` của repo MultiTQ, đọc để biết định dạng file
KG) đã kích hoạt cảnh báo execution-risk của hệ thống. Tôi KHÔNG chạy, clone,
giải nén, sao chép hay thực thi nội dung đó; chỉ dùng các sự kiện đọc được từ nó
(định dạng file KG: 4 cột tab-separated lhs/rel/rhs/timestamp) để viết tài liệu.
Script `t0-data/build_corpus.py` là code gốc do tôi viết, không sao chép từ file
đó. Các file model e5 chỉ tải về dạng dữ liệu, không load/không chạy trên VM này.

## 1. Kiểm chứng bản nháp week1-prep — KẾT QUẢ: ĐÚNG, đã sửa 3 lỗi nhỏ trong tài liệu + 1 lỗi trình bày

### 1.1 docker-compose.minimal.yml — PASS
- `yaml.safe_load` parse thành công. Services: neo4j, qdrant, opensearch, mongo,
  redis, ollama (mặc định) + workspace (profile `workspace`).
- Tổng đúng như README ghi: limits **23,00 GB**, reservations **5,75 GB** (6 service
  mặc định; workspace profile không tính). Lưu ý: lần tính đầu bằng script sai
  (512M/256M bị tính thành 512/256 GB) — đã tính lại đúng bằng hàm chuyển M→G.
- Mọi biến `${VAR}` trong dòng code (không tính comment) đều có giá trị mặc định
  (`:-...`): 11 biến — NEO4J/QDRANT/OPENSEARCH/MONGO/REDIS/OLLAMA_VOLUME,
  EXTERNAL_DATASETS_PATH, EXTERNAL_SRC_PATH, INTERNAL_SRC_PATH,
  EXTERNAL_MODELS_PATH, INTERNAL_MODELS_PATH. Không biến nào thiếu default.
- Đối chiếu file gốc `personalai-repo/deployment/docker-compose.yaml` (15 service
  đang hoạt động, milvus đã comment):
  - Image giữ nguyên: neo4j:5.21.0-enterprise, qdrant/qdrant, opensearch:2.11.0,
    mongo:7.0.9, redis:latest, ollama/ollama:0.24.0 (= image của service gốc
    `ollama_agent`, chỉ đổi tên service thành `ollama`).
  - Cổng giữ nguyên file gốc: neo4j 7474/7680, qdrant 6333/6334, opensearch
    9200/9600, mongo 27017, redis 6380:6379. Ngoại lệ duy nhất (đã ghi rõ trong
    P0-minimal-stack.md §3): ollama 11434:11434 thay vì 11437:11434 của file gốc.
  - Tổng tài nguyên file gốc kiểm chứng lại: limits 184 GB / reservations 100 GB
    (khớp đúng Giai đoạn 0 §A2).
  - Đếm service file gốc: 15 = 6 giữ lại + workspace (profile) + 8 bỏ
    (blazegraph, falkordb, elasticsearch, weaviate, mysql, postgresql,
    ollama_metrics_proxy, empty_workspace). Bảng §4 của P0-minimal-stack.md liệt
    kê thêm milvus (đã comment trong file gốc) và mongo_ui/redis_ui (chỉ có trong
    file kg_building) — đã ghi rõ nguồn từng dòng, không sai số lượng.
  - Volume redis `../configs/redis/redis.conf`: file tồn tại thật tại
    `personalai-repo/configs/redis/redis.conf` (kiểm chứng bằng `ls`).
  - Giảm limits/reservations so với file gốc (ví dụ neo4j 8G→4G, qdrant 10G→4G,
    ollama 32G→8G) là giá trị NHÁP, đã ghi rõ "cần kiểm chứng ở P0" — không phải lỗi.

### 1.2 4 script T0 trong tkg-fixes/ — PASS (bash -n OK cả 4, trước và sau khi sửa)
- `bash -n` OK: retrieval_launch.sh, build_index_e5.sh, train_grpo_tkg.sh,
  test_grpo_multitq_qwen.sh.
- Diff từng draft với file gốc (chỉ tính dòng code, bỏ comment/header):
  - retrieval_launch.sh: khác DUY NHẤT 1 dòng — `tkg_retriever.py` →
    `tkg_retriever_sever.py` (dòng 17 gốc). Mọi thứ khác giống hệt gốc.
  - build_index_e5.sh (so với build_index_bge.sh gốc): khác đúng các điểm đã ghi
    — retriever_name bge→e5, model bge-m3→e5-base-v2, save_dir .../bge→.../e5,
    CUDA_VISIBLE_DEVICES 0–7→0,1, thêm bước `cp` corpus sang `index_full/` cuối
    script. `--pooling_method mean`, `--faiss_type Flat`, `--max_length 256`,
    `--batch_size 512`, `--use_fp16`, `--save_embedding` giống hệt gốc.
  - train_grpo_tkg.sh: khác đúng các điểm đã ghi — BASE_MODEL base→Instruct,
    EXPERIMENT_NAME đổi theo model, thêm `export CUDA_VISIBLE_DEVICES=0`,
    train_batch_size 256→32, val_batch_size 1024→128, ppo_mini 256→32,
    ppo_micro 64→4, log_prob_micro 128→8 (rollout + ref),
    tensor_model_parallel_size 2→1, logger wandb→console, n_gpus_per_node 8→1,
    retriever.topk 10→15. Mọi giá trị còn lại giống hệt gốc.
  - test_grpo_multitq_qwen.sh: khác đúng các điểm đã ghi — BASE_MODEL trỏ
    checkpoint thật, EXPERIMENT_NAME đã điền, thêm `export CUDA_VISIBLE_DEVICES=0`,
    cùng các giảm batch/logger/n_gpus như train. topk=15, temperature 0.01,
    total_training_steps=400, reward 0/0/0, val_only=true giữ nguyên.
- Số dòng trích dẫn trong T0-fixes.md kiểm chứng lại bằng `grep -n` trên file gốc:
  train — BASE_MODEL dòng 25, train_batch_size 35, val_batch_size 36, ppo_mini 49,
  ppo_micro 50, rollout log_prob 54, tensor_parallel 55, ref log_prob 58, logger
  67, n_gpus 71, total_training_steps 78 (=80), topk 83 (=10) — TẤT CẢ ĐÚNG.
  test — BASE_MODEL dòng 25, EXPERIMENT_NAME 26, total_training_steps 78 (=400),
  topk 83 (=15) — TẤT CẢ ĐÚNG. retrieval_launch.sh dòng 17 — ĐÚNG.
- `trainer.logger=['console']` hợp lệ: `tkg-repo/verl/trainer/config/ppo_trainer.yaml`
  dòng 170: `logger: [ 'console', 'wandb' ]`.
- Launch script khớp argparse của `tkg_retriever_sever.py` dòng 527–532
  (`--index_path`, `--corpus_path`, `--retriever_model`, `--faiss_gpu`,
  `--topk` mặc định 10, `--embeddings_path`); uvicorn chạy cổng 8000 (dòng 552–553).
- File `tkg_retriever_sever.py` bắt buộc GPU (`model.cuda()` trong load_model) —
  khớp ghi chú trong evidence/06: retriever không chạy được trên CPU-only.
- Khẳng định trong P0-minimal-stack.md §1 đã kiểm chứng lại:
  - `notebooks/kg_building/docker-compose.yaml` có đúng **9 service**: neo4j,
    mongo, mongo_ui, qdrant, redis, redis_ui, opensearch, ollama_agent, workspace.
  - `kgconn_params.yaml` chọn vendor: neo4j (graph), qdrant (dense),
    opensearch (sparse/BM25), mongo (persistent cache), redis (ram cache),
    sqlite (inference stats).
  - Cổng mặc định trong code: neo4j 7680, qdrant 6333, opensearch 9200, mongo
    27017, redis 6380 (trong `src/db_drivers/*/connectors/configs.py`).

### 1.3 Lỗi đã phát hiện và đã sửa trong phiên này
| # | Lỗi | Sửa |
|---|---|---|
| V1 | T0-fixes.md §Bug 3 và header `build_index_e5.sh` liệt kê `--pooling_method mean` như một điểm ĐÃ ĐỔI — sai: script BGE gốc đã truyền `mean` sẵn. Giá trị `mean` đúng cho e5 (MODEL2POOLING["e5"]="mean") nhưng không phải điểm đổi. | Sửa wording cả 2 chỗ thành "GIỮ NGUYÊN (đã là mean trong script gốc)". |
| V2 | P0-minimal-stack.md §1 trích nguồn cổng mặc định là `src/db_drivers/*/configs.py` — đường dẫn này không chính xác: các file nằm ở `src/db_drivers/*/connectors/configs.py` (mặc dù mỗi driver cũng có file configs.py ở cấp trên). | Sửa đường dẫn trích dẫn thành `src/db_drivers/*/connectors/configs.py`. Giá trị cổng không đổi (đã kiểm chứng đúng). |
| V3 | Train/test draft đặt `export CUDA_VISIBLE_DEVICES=0` SAU khối `echo` in "GPUs: ..." nên log sẽ in trống (lỗi trình bày, không ảnh hưởng chạy — file gốc cũng in trống). | Dời `export CUDA_VISIBLE_DEVICES=0` lên trước khối echo ở cả 2 script; `bash -n` lại OK cả 2. |

## 2. Chuẩn bị dữ liệu T0 — corpus: ĐỊNH DẠNG ĐÃ XÁC ĐỊNH, NHƯNG CHƯA BUILD ĐƯỢC (BLOCKER: thiếu file sự kiện)

### 2.1 Định dạng corpus_full.jsonl đã xác định (đọc code repo dạng text)
- `retriever/index_builder.py` `load_corpus()`: load file bằng
  `datasets.load_dataset('json')`; `encode_all()` embed trường **`contents`**
  (với e5 thì thêm tiền tố `"passage: "`). File phải là JSONL, mỗi dòng có
  trường `contents` dạng chuỗi.
- `retriever/tkg_retriever_sever.py`:
  - `extract_date_from_doc()`: ưu tiên trường **`time`** (YYYY-MM-DD), nếu không
    có thì regex `(\d{4}-\d{2}-\d{2})` trên `contents`.
  - `_build_time_index()` + `_find_first_ge()`/`_find_first_gt()` dùng **binary
    search** trên danh sách thời gian của corpus → corpus **BẮT BUỘC phải sắp xếp
    theo thời gian tăng dần**, nếu không các bộ lọc before/after/between/specific
    trả kết quả sai.
  - Endpoint `/retrieve_time_batch` trả về mỗi doc dạng
    `{"document": {"id": ..., "contents": ...}, "index": ..., "score": ...}`.
- `llm_agent/llm_agent/generation_tkg.py` `_extract_timestamp_from_contents()`:
  regex `r'\bat\s+(\d{4}(?:-\d{2}(?:-\d{2})?)?)'` — agent chỉ trích được timestamp
  khi `contents` chứa cụm từ **`at YYYY-MM-DD`** (hoặc `at YYYY` / `at YYYY-MM`).
- Định dạng dòng corpus kết luận: `{"id": <int>, "contents": "<lhs> <rel> <rhs> at <YYYY-MM-DD>", "time": "<YYYY-MM-DD>"}`, sắp xếp theo `time` tăng dần, khử trùng lặp.
- `index_builder.py` KHÔNG cần parquet (chỉ load JSON). Không chuyển parquet
  trong phiên này. Việc chuyển train/test JSON → parquet cho veRL vẫn là việc
  còn lại của T0 (cần đọc schema `verl/trainer/main_ppo_tkg.py`).

### 2.2 BLOCKER: 3 file JSON đã tải chỉ chứa câu hỏi, không chứa sự kiện
- Kiểm tra trực tiếp 3 file trong `prep-2026-11-22/multitq/`:
  - train.json: list 386.787 bản ghi; dev.json: 57.979; test.json: 54.584.
    Tổng 499.350 câu hỏi.
  - [ĐÍNH CHÍNH 22/11 tối, phiên kiểm chứng cuối: số đếm test.json đúng là
    54.584 (không phải 54.484), tổng 499.350 (không phải 499.250) — đếm lại
    bằng parser JSON; kích thước file và SHA-256 không đổi. Xem
    `week1-prep/evidence/final-verification-2026-11-22.md` §1.5.]
  - Mỗi bản ghi chỉ có 7 trường: `quid`, `question`, `answers`, `answer_type`,
    `time_level`, `qtype`, `qlabel`. **Không có trường evidence/facts nào.**
- Kết luận: KHÔNG THỂ build corpus sự kiện từ 3 file này. Corpus mà retriever
  cần là các sự kiện thời gian (quadruple lhs/rel/rhs/timestamp) của đồ thị tri
  thức ICEWS, không phải câu hỏi. Build corpus từ câu hỏi sẽ cho retriever trả
  về câu hỏi thay vì bằng chứng — sai hoàn toàn mục đích.
- Nguồn sự kiện đúng (xác định từ README của repo dataset, đọc qua API GitHub):
  `github.com/czy1999/MultiTQ` → `data/Dataset.zip` (**40.536.681 byte**), giải
  nén ra `data/MultiTQ/` chứa các file KG dạng tab-separated
  (`lhs<TAB>rel<TAB>rhs<TAB>timestamp`, theo `MultiQA/tkbc/process_icews.py`
  — chỉ đọc text, không chạy). Layout chính xác bên trong zip (tên thư mục con
  `enhanced_kg_new/` và tên file train/valid/test.txt) CHƯA kiểm chứng được nếu
  không tải về.
- Theo đúng nhiệm vụ phiên này ("Không tải thêm dữ liệu nào khác"), tôi KHÔNG
  tải Dataset.zip. Việc cần làm ở T0:
  1. Tải `data/Dataset.zip` từ `github.com/czy1999/MultiTQ` (~40,5 MB) và giải nén.
  2. Xác nhận tên thư mục/file KG bên trong (dự kiến `enhanced_kg_new/` với
     `train.txt` / `valid.txt` / `test.txt`).
  3. Chạy script `t0-data/build_corpus.py --kg-dir <thư mục KG> --out <...>/corpus_full.jsonl`
     (đã viết sẵn, xem §2.3).

### 2.3 Script build corpus đã viết sẵn + kiểm thử trên dữ liệu giả lập — PASS
- File: `t0-data/build_corpus.py` (code gốc viết cho T0, không sao chép từ repo).
  Đọc các file `train.txt` / `valid.txt` / `test.txt` (tab-separated), bỏ dòng sai
  định dạng và ngày sai, khử trùng lặp, sắp xếp theo thời gian tăng dần, ghi
  JSONL `{"id", "contents", "time"}` + file `.stats.json` (số dòng, SHA-256, ngày
  đầu/cuối).
- Kiểm thử trên dữ liệu giả lập tự tạo (7 dòng gồm 1 trùng lặp, 1 sai định dạng,
  1 ngày sai): kết quả 4 dòng, sắp xếp đúng theo thời gian, id 0–3 liên tục,
  mọi dòng `contents` đều khớp cả 2 regex của repo (server `YYYY-MM-DD` và agent
  `at YYYY-MM-DD`). SHA-256 output:
  `4a674ff2ca3e9769677c6fb14c15da9c4927413dae1b64c5bc05cce678602207`.
  Log đầy đủ: `t0-data/evidence/build-corpus-synthetic-test.log`.
- Script CHƯA chạy trên dữ liệu thật (chưa có file KG) — T0 chạy lần đầu trên
  dữ liệu thật rồi kiểm tra lại stats.

## 3. Model e5-base-v2 — ĐÃ TẢI XONG (9 file, ~439 MB)
- HF repo id xác nhận: **`intfloat/e5-base-v2`** (API trả HTTP 200; 1.015.167 lượt
  tải). Tải bằng curl qua `resolve/main` (chỉ tải file, không chạy model).
- Thư mục: `t0-data/e5-base-v2/`. Log: `t0-data/evidence/e5-download.log`,
  hash: `t0-data/evidence/e5-hashes.txt`.
- Không tải `pytorch_model.bin` (437.997.357 byte — trùng trọng số với
  `model.safetensors`; `load_model` ưu tiên safetensors) và không tải các thư mục
  `onnx/` / `openvino/` (không cần cho AutoModel).

| File | Kích thước (byte) | SHA-256 |
|---|---|---|
| config.json | 650 | 01cc39aa39538a8179aa131c8a16adc03b506c92009f091502e4eb0c702f5f78 |
| model.safetensors | 437.955.512 | d0d559c47d5f71b1d280b13b62a2657f3e3bc70c0786f9ab91a36545e6a8f693 |
| tokenizer.json | 711.396 | d241a60d5e8f04cc1b2b3e9ef7a4921b27bf526d9f6050ab90f9267a1f9e5c66 |
| tokenizer_config.json | 314 | ae83fa6ca0333117ff12606020af925d648667ef70d92ff7f27d781ba0ca4544 |
| vocab.txt | 231.508 | 07eced375cec144d27c900241f3e339478dec958f92fddbc551f295c992038a3 |
| special_tokens_map.json | 125 | b6d346be366a7d1d48332dbc9fdf3bf8960b5d879522b7799ddba59e76237ee3 |
| modules.json | 387 | c6e29747481e8b5dd2b58401966aeac910de39092f90cda9a704b1545f902b04 |
| sentence_bert_config.json | 57 | 948201d8329907aae938fa62f9ceeed53f5694dacc2b87b9f3b78b37ee986529 |
| 1_Pooling/config.json | 200 | f586ab6c734af7b8d14d898bfa7faa886f23b46f86dd1730514309893af13d75 |

- Tổng 9 file: ~438,9 MB. Kích thước từng file khớp đúng tree API của HuggingFace.
- Lưu ý cho T0: `index_builder.py` đặt `HF_HUB_OFFLINE=1` và load model với
  `local_files_only=True`, nên ở T0 copy toàn bộ thư mục này vào
  `$PROJECT_ROOT/model/e5-base-v2` trước khi chạy `build_index_e5.sh`. KHÔNG
  cần tải lại model trên Kaggle/Colab.
- File model chỉ tải về dạng dữ liệu, không load/không chạy trên VM này.

## 4. Commit PersonalAI 82bf3ac — CÒN TỒN TẠI (GitHub API, read-only)
- GET `https://api.github.com/repos/Dzigen/PersonalAI/commits/82bf3ac` → HTTP 200.
- SHA đầy đủ: `82bf3ace9c2bf06013d1af4034abaef7ac1fc442`.
- Ngày: `2026-10-12T20:48:23Z`. Tác giả: Dzigen <60009703+Dzigen@users.noreply.github.com>.
- Message: `Update README.md`.
- URL: https://github.com/Dzigen/PersonalAI/commit/82bf3ace9c2bf06013d1af4034abaef7ac1fc442
- Kết luận: P0 CÓ THỂ pin commit này. Không chạy lệnh git nào trong thư mục clone
  (đúng ranh giới §0).

## Còn lại cho T0 (Tuần 3, 12–18/12) — sau phiên này
1. Tải + giải nén `data/Dataset.zip` (czy1999/MultiTQ, ~40,5 MB); xác nhận layout
   file KG bên trong; chạy `t0-data/build_corpus.py` để ra `corpus_full.jsonl`,
   rồi copy vào `data/multitq/` (và `data/multitq/index_full/` theo script build).
2. Copy `t0-data/e5-base-v2/` vào `$PROJECT_ROOT/model/e5-base-v2` trên Kaggle.
3. Copy 4 script đã sửa trong `week1-prep/tkg-fixes/` vào `tkg-repo/scripts/`
   (sau khi sao lưu 3 script gốc); điền `PROJECT_ROOT` trong cả 4 script.
4. Chuyển train/test JSON → parquet cho veRL (đọc schema `main_ppo_tkg.py`).
5. Chạy thử build index trên tập con nhỏ (cắt corpus 1.000 dòng) rồi mới chạy full.
6. Pin version môi trường ở T0; kiểm chứng `total_training_steps=400` (val_only).

## Còn lại cho P0 (Tuần 1, 28/11–4/12) — sau phiên này
1. Checkout commit đã chọn (pin `82bf3ac` — đã xác nhận còn tồn tại, xem §4) và
   diff 3 file (`deployment/docker-compose.yaml`,
   `notebooks/kg_building/docker-compose.yaml`,
   `notebooks/kg_building/create/kgconn_params.yaml`) với HEAD `fb65119`.
2. Copy `docker-compose.minimal.yml` + `.env.example` vào
   `personalai-repo/deployment/`, chạy `up -d`, kiểm tra từng service +
   `ollama pull qwen2.5:7b` (checklist P0-minimal-stack.md §8).
3. Ghi digest image thực tế sau lần pull đầu; thử Neo4j Community nếu muốn tránh
   Enterprise (chưa kiểm chứng).
4. Sửa cổng trong `kgconn_params.yaml` của lần chạy về đúng cổng của stack tối thiểu.

## Câu hỏi mở (không đổi)
- Cấu hình máy cá nhân (RAM/GPU/OS/Docker Desktop?) — PENDING, hỏi Triệu sau.
- Xác minh số điện thoại Kaggle để mở GPU — Triệu làm trước tuần 3.
- File compose ở commit `82bf3ac` có đúng 14 service như lần đếm 12/11 không —
  chỉ biết sau khi diff ở P0.
- Điều khoản dùng Neo4j Enterprise cho khóa luận sinh viên — chưa kiểm chứng.
- GRPO full-parameter 7B trên 1 GPU T4 16GB có OOM không — chỉ biết khi chạy thử.
