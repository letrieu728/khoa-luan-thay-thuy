# PersonalAI 2.0 — P1 smoke trên Google Colab miễn phí

**Kết luận: KHẢ THI, với điều kiện.** Stack tối thiểu 6 service chạy được bằng
binary/tarball Linux gốc trên Colab miễn phí (T4 16GB VRAM, ~12,7GB RAM, 2 vCPU,
~100GB đĩa). GPU là yêu cầu BẮT BUỘC — không có GPU thì dừng ngay ở cell 1.
RAM là điểm nghẽn: ~8,5–9,5GB lúc chạy ổn định, còn ~3GB dự phòng.

File chạy: `colab-personalai-p1.ipynb` (16 cell: 3 markdown + 13 code, đã kiểm
tra JSON hợp lệ + cú pháp từng cell). Upload lên Colab, chọn Runtime T4 GPU,
chạy lần lượt từ trên xuống.

## Bảng RAM / VRAM / đĩa (đã kiểm chứng qua HTTP HEAD/API ngày 23/11/2026)

| Thành phần | RAM | VRAM | Tải về | Nguồn / version |
|---|---:|---:|---:|---|
| Neo4j 5.21.0 Community | ~1,5 GB (heap 512m–1g, pagecache 512m) | – | 121 MB | dist.neo4j.org, HTTP 200 |
| Qdrant 1.20.2 | ~0,4 GB | – | 34 MB | GitHub releases, latest 23/11/2026 |
| OpenSearch 2.11.0 | ~1,4 GB (heap 512m) | – | 785 MB | artifacts.opensearch.org, HTTP 200 |
| MongoDB 7.0.9 | ~0,7 GB (WiredTiger cap 0,5GB) | – | 81 MB | fastdl.mongodb.org, HTTP 200 |
| Redis 7 (apt) | ~0,1 GB | – | ~50 MB | apt Ubuntu 22.04 |
| Ollama server v0.40.17 | ~0,4 GB | ~6,0 GB (qwen2.5:7b 4,7GB + KV 8K ctx) | 1,47 GB + model 4,7 GB | GitHub releases latest; install.sh tự detect GPU + bundle CUDA |
| Python workspace (torch + e5-large + haystack + lingua) | ~2,3 GB | ~2,5 GB (e5-large fp32 2,24GB) | pip ~1,5–2,5 GB + e5 2,24 GB | HF intfloat/multilingual-e5-large, model.safetensors 2.239.611.368 byte |
| OS + Jupyter | ~1,0 GB | – | – | |
| **Tổng** | **~8,5–9,5 / 12,7 GB** | **~9 / 15 GB** | **~13–15 GB / ~100 GB** | |

## Entry point thật của P1 smoke (đọc từ code repo, HEAD fb65119)

- **Memorize:** `notebooks/kg_building/create/create_kg.py`, chạy bằng
  `build_graph.sh` (`python3 create_kg.py <kgconn> <kgenv> <kghyperp>`).
  Trước đó phải chạy `init_file_structure.py` + `prepare_kg_config.py` +
  `prepare_mem_config.py` + `prepare_cache_configs.py` (theo `init_graph.sh`).
  Loader HotpotQA có sẵn trong `create_kg.py`
  (`hotpotqa_distractor_validation_cload`, đọc `relevant_contexts.csv`).
- **QA:** class `PersonalAI` trong `src/main.py` (`answer_question()` /
  `update_memory()`); notebook dùng trực tiếp `QAPipeline` theo mẫu
  `notebooks/evaluation/personalai/remote_knowledge_graph_bfs.ipynb`
  (weak reasoner + BFS, lang `en`), trỏ vào vendor thật.
- **Service `workspace` KHÔNG cần cho P1:** nó chỉ là môi trường dev của tác
  giả; `build_graph.sh` chạy plain `python3` trong container đó, và trên Colab
  thì chính Colab runtime là môi trường chạy code.

## Thời gian ước tính

Setup 45–70 phút (tải + pip + khởi động service) · init + prepare 5–10 phút ·
Memorize 20 docs 40–80 phút · QA 20 câu 40–80 phút · **tổng ~2,5–4 giờ**,
vừa trong 1 phiên Colab 12 giờ.

## Rủi ro lớn nhất

1. **RAM cạn (OOM kill)** — ~9GB/12,7GB lúc ổn định; đã đặt trần heap mọi
   service (Neo4j heap 1g, OpenSearch heap 512m, MongoDB WiredTiger 0,5GB).
   Nếu service chết không rõ lý do, xem `dmesg` và làm theo mục troubleshooting
   trong notebook.
2. **Colab không cấp GPU** (lúc cao điểm chỉ có CPU) — dừng ngay, không cố chạy.
3. **Ngắt phiên 12 giờ / idle ~90 phút** — mọi cell đều checkpoint + resume
   (service đang chạy thì bỏ qua, file đã tải thì bỏ qua, doc/câu đã xong thì
   bỏ qua). Kết quả lưu `/content/pai/results/` — tải về hoặc copy sang Drive
   ngay sau cell tổng kết, vì VM Colab là tạm thời.
4. **pip install / import** — repo import eager toàn bộ vendor connector
   (chroma/elasticsearch/opensearch/qdrant/weaviate/kuzu/falkordb/blazegraph/
   mysql/postgres/gigachat/openai) nên phải cài đủ gói; cell 7 tự chẩn đoán
   module thiếu và cài thêm. Rủi ro chưa kiểm chứng được nếu không chạy thử:
   version `haystack-ai` mới có thể lệch API so với code repo.
5. **Ollama mặc định cổng 11437** (không phải 11434) và context mặc định 2048
   token — notebook chạy Ollama ở 11437 với `OLLAMA_CONTEXT_LENGTH=8192`.

## Điểm lệch chính so với thiết kế gốc (ghi vào báo cáo)

Binary thay Docker · Neo4j Community thay Enterprise · Qdrant 1.20.2 thay
image không pin · Ollama v0.40.17 qua install.sh thay image 0.24.0 ·
agent GigaChat → Ollama/qwen2.5:7b · `create_kg.py` dùng bản copy đã vá
(20 docs + resume, file gốc không sửa) · chấm điểm QA bằng exact-match/
contains do nhóm tự định nghĩa (không phải LLM-as-a-Judge của bài báo).

## Checkpoint resume

Mỗi cell kiểm tra trạng thái trước khi làm: cổng đã nghe / file đã tồn tại /
marker `.pip_done` / `item{i}` trong `tmp_extracted_triplets/` / dòng đã có
trong `qa_results.jsonl`. Mất kết nối thì mở lại notebook và chạy lại từ đầu
các cell — phần đã xong sẽ được bỏ qua. Nếu VM bị thu hồi thì phải chạy lại
từ cell 2 (dữ liệu KG mất theo VM).

## Sửa 26/11/2026 — Qdrant bản musl (lần chạy P1 đầu tiên lỗi ở CELL 3)

- Lần chạy 26/11 tối (trên Chrome của Triệu, Colab T4): CELL 1 (GPU) + CELL 2
  (tải binary) OK, Neo4j lên OK, nhưng Qdrant không mở cổng 6333 sau 120s.
  Log `/content/pai/logs/qdrant.log`: binary gnu đòi `GLIBC_2.43` mà Colab
  không có (binary v1.20.2 build 16/11/2026).
- **Sửa:** CELL 2 đổi sang bản `qdrant-x86_64-unknown-linux-musl.tar.gz`
  (static, không phụ thuộc glibc; đã kiểm chứng asset tồn tại, HTTP 200,
  35.563.206 B). Trên runtime đang chạy dở: thêm cell vá tải bản musl đè lên
  binary cũ rồi chạy tiếp từ CELL 3 (Neo4j đã chạy sẽ được bỏ qua).

## Sửa 26/11/2026 (2) — OpenSearch chạy bằng user riêng (không chạy được bằng root)

- Sau khi vá Qdrant (musl), CELL 3 chạy tiếp: Qdrant lên OK (port 6333 sau
  5s), nhưng OpenSearch không mở cổng 9200 sau 300s. Log:
  `java.lang.RuntimeException: can not run opensearch as root` — Colab chạy
  bằng root, OpenSearch từ chối chạy bằng root.
- **Sửa:** CELL 3 tạo user `opensearch`, chown thư mục opensearch/data/logs
  cho user đó, và khởi động OpenSearch bằng `sudo -u opensearch env
  OPENSEARCH_JAVA_OPTS=...`. Trên runtime đang chạy dở: thêm cell vá tương tự
  (khởi động OpenSearch bằng user opensearch + chờ cổng 9200) rồi chạy tiếp
  CELL 3 (sẽ bỏ qua Neo4j/Qdrant/OpenSearch đã chạy).

## Sửa 26/11/2026 (3) — OpenSearch cần cài demo config (cert) trước khi chạy

- Sau sửa (2), OpenSearch qua được lỗi root nhưng chết lúc load security
  plugin: `plugins.security.ssl.transport.keystore_filepath or ...
  must be set if transport ssl is requested` — tarball chưa có cert demo.
- **Sửa:** CELL 3 chạy `install_demo_configuration.sh` (bằng user
  `opensearch`, chỉ khi chưa có `config/esnode.pem`) trước khi khởi động
  OpenSearch — tạo cert demo + user admin/admin, khớp với health check
  https + admin/admin của notebook. Trên runtime đang chạy dở: cell vá tương
  tự (cài demo config -> khởi động -> chờ cổng 9200 -> curl kiểm tra).

## Sửa 26/11/2026 (4) — demo installer là script tương tác, cần cờ `-y -i`

- Sửa (3) chạy installer không cờ: script hỏi `Install demo certificates?
  [y/N]`, đọc EOF (không có stdin) rồi **thoát 0 mà không làm gì** — không
  cert nào được tạo, OpenSearch chết lại cùng lỗi cũ. Đã đọc script gốc
  (opensearch-project/security 2.11.0.0) để xác nhận.
- **Sửa:** gọi `install_demo_configuration.sh -y -i` (`-y` bỏ qua mọi câu
  hỏi; `-i` thêm `allow_default_init_securityindex: true` để security index
  tự khởi tạo với admin/admin). Không tắt security plugin được: code repo
  (`OpenSearchVectorConnector`/`OpenSeachBM25Connector`) dùng
  `use_ssl=True` + http_auth admin/admin nên bắt buộc HTTPS + auth.

## Ghi chú 26/11/2026 (5) — CELL 3 trên bản Colab bị hỏng indent, dùng cell RESUME

- Sau sửa (4): cert demo đã tạo (`esnode.pem` có), OpenSearch mở cổng 9200
  sau 25s; installer exit 1 chỉ ở bước phụ ghi `securityadmin_demo.sh`
  (Permission denied ở cwd) — vô hại. Curl lúc đó báo "OpenSearch Security
  not initialized" (security index chưa init xong lúc vừa mở cổng; cờ `-i`
  đã bật auto-init).
- **CELL 3 trên bản Colab bị hỏng**: `IndentationError` ở dòng 8 — hậu quả
  của lần Find/Replace toàn notebook khi nhập cell vá (đã Ctrl+Z nhưng vẫn
  lệch). File notebook local vẫn đúng (py_compile OK).
- **Cách xử lý:** không sửa CELL 3 trên Colab; thêm cell RESUME gồm đúng
  khối 4–6 của CELL 3 (MongoDB + user, Redis, Ollama) + chờ security index
  init (poll curl, nếu cần chạy securityadmin.sh), rồi chạy CELL 4→13.
  Neo4j/Qdrant/OpenSearch đã chạy sẵn nên bỏ qua.

## Sửa 26/11/2026 (6) — đổi thứ tự: clone repo (CELL 6) trước chẩn đoán import (CELL 7)

- Lần chạy 26/11: RESUME cell lên đủ 6 service; CELL 4 pull qwen2.5:7b OK
  (100% GPU, 5039MiB/15360MiB); CELL 5 pip exit 1 (cài một phần); CELL 6
  (chẩn đoán import) tự cài thêm gần đủ (chỉ còn `levenshtein` — repo không
  import module này, đã grep `src/` + `notebooks/`) rồi chết ở
  `from src import ...` vì **repo chưa clone** (clone nằm ở CELL 7 chạy sau).
  Lỗi thiết kế notebook của nhóm.
- **Sửa:** hoán đổi hai cell — clone thành CELL 6, chẩn đoán import thành
  CELL 7; cập nhật tham chiếu ở CELL 5 + mục troubleshooting. Trên runtime
  Colab đang chạy dở (bản cũ): chạy CELL 7 (clone) trước, rồi CELL 6, rồi
  CELL 8→13.

## Sửa 26/11/2026 (7) — cache import cũ + thiếu `picologging`

- Sau khi clone xong, CELL 6 vẫn báo "No module named 'src'": kernel Colab
  đã cache thư mục `/content/pai/repo` từ lần chạy trước (lúc repo chưa
  clone) nên không thấy `src/` mới. `importlib.invalidate_caches()` gỡ được
  — lỗi chuyển thành "No module named 'picologging'" (gói repo cần nhưng
  CELL 5 pip exit 1 không cài, và bảng NEED của CELL 6 thiếu).
- Đã kiểm chứng qua GitHub API: cây thư mục ở 82bf3ac bình thường (`src/`,
  `notebooks/`, `deployment/`... đều có) — worktree trên Colab không hỏng;
  listing "repo root" trong chẩn đoán là đọc nhầm.
- **Sửa:** CELL 7 (chẩn đoán, sau hoán đổi) thêm `importlib.invalidate_caches()`
  sau `sys.path.insert` + thêm `picologging` vào NEED. Trên runtime đang chạy:
  cell vá cài `picologging` + vòng lặp cài-thử import tối đa 10 lần rồi chạy
  CELL 8→13.

## Sửa 26/11/2026 (8) — `picologging` không cài được trên Colab, dùng shim logging chuẩn

- `pip install picologging` thất bại 10/10 lần (Failed building wheel):
  picologging mới nhất 0.9.3 chỉ có wheel tới cp312, Python của Colab mới
  hơn nên pip phải build từ sdist và build lỗi.
- Repo chỉ dùng picologging ở `src/utils/logger.py`
  (`import picologging as logging` + `import picologging.handlers`) — thuần
  logging, không ảnh hưởng kết quả Memorize/QA.
- **Sửa:** ghi shim `picologging` vào site-packages trỏ về `logging` chuẩn
  (cả `handlers`), trong CELL 7 chẩn đoán (chỉ khi import thật thất bại) và
  cell vá trên runtime đang chạy. Đây là thích ứng môi trường Colab, cần
  nêu trong báo cáo (không phải thay đổi phương pháp của bài báo).

## Sửa 27/11/2026 (9) — ghim phiên bản haystack theo requirements của repo

- Shim picologging chạy được; import đi tiếp qua `pysqlite3`,
  `langchain_community` rồi kẹt ở
  `haystack_integrations.document_stores.elasticsearch` (vòng lặp vá thử
  `pip install <tên module có dấu chấm>` nên không bao giờ được). Colab chạy
  Python 3.13.16.
- Repo ghim trong `deployment/requirements.txt`: `haystack-ai==2.18.1`,
  `elasticsearch-haystack==4.1.0`, `opensearch-haystack==4.4.0`,
  `haystack-experimental==0.13.0`, `weaviate-haystack==6.3.0`,
  `elasticsearch==8.19.1`, `opensearch-py==2.8.0`, `pysqlite3==0.5.4`,
  `langchain_community==0.3.31`, `picologging` (không ghim).
- **Sửa:** CELL 5 ghim họ haystack theo requirements của repo; cell vá trên
  runtime cài bộ đã ghim rồi thử import với bảng ánh xạ module→gói (module
  có dấu chấm không cài trực tiếp bằng pip được).

## Sửa 27/11/2026 (10) — `base_path` dùng cho cả sys.path lẫn đường dẫn dữ liệu, thêm PYTHONPATH

- CELL 8 viết xong 3 yaml nhưng `prepare_kg_config.py` chết: script dùng
  `WORKSPACE_CONTAINER_DIRS.base_path` cho cả `sys.path.insert` (cần gốc
  repo chứa `src/`) lẫn đường dẫn dữ liệu (`data/knowledge_graphs/...`).
  Trên Docker hai thứ trùng nhau (`/home/workspace`); trên Colab
  `base_path='/content/pai'` đúng cho dữ liệu nhưng `src/` nằm ở
  `/content/pai/repo/src` nên import trong subprocess chết.
- **Sửa:** giữ `base_path='/content/pai'`, thêm `PYTHONPATH=/content/pai/repo`
  vào mọi lệnh chạy script của repo (CELL 8: init + 3 prepare; CELL 9:
  create_kg đã vá; CELL 10: check_kg). Trên runtime đang chạy: cell vá đặt
  `os.environ['PYTHONPATH']` (subprocess sau thừa hưởng) + chạy lại 3 script
  prepare rồi đi tiếp CELL 9→13.

## Sửa 27/11/2026 (11) — Neo4j Community không hỗ trợ CREATE DATABASE

- CELL 9 (Memorize) chết sau 1,1 phút, 0/20 docs:
  `neo4j.exceptions.ClientError: Neo.ClientError.Statement.UnsupportedAdministrationCommand`.
  Nguyên nhân (xác minh từ code clone):
  `Neo4jGraphConnector.py:32` và `Neo4jTreeConnector.py:35` chạy
  `CREATE DATABASE {db}{table} IF NOT EXISTS` — multi-database là tính năng
  Enterprise (`neo4j:5.21.0-enterprise` trong compose gốc); Colab cài bản
  Community nên lệnh bị từ chối. Session cũng mở theo database đặt tên đó
  (dòng 78 / 73).
- **Sửa (đã ghi vào CELL 6, ngay sau clone, idempotent):** vá 2 file
  connector trong clone trên Colab — bọc `CREATE DATABASE` trong try/except
  (bỏ qua nếu lỗi) và đổi session sang database mặc định `neo4j`. Đã kiểm
  tra khô (dry-run) trên bản clone local: cả 2 file khớp đúng chuỗi cần vá.
  File gốc trên máy này không bị đụng (chỉ đọc).
- Trạng thái khi dừng 27/11 00:40 (Triệu chọn tắt máy, mai làm tiếp):
  cấu hình đã sinh xong (3 script prepare exit 0), Memorize chưa nạp được
  tài liệu nào. Mai chạy lại từ notebook sạch này: dựng môi trường
  ~30–45 phút rồi Memorize + QA.

## Sửa 27/11/2026 (12) — pip cài nguyên tử: 1 gói build lỗi làm hỏng cả đợt

- Lần chạy lại 27/11 (notebook sạch tải lên mới): CELL 1–6 OK (GPU T4, 6 dịch
  vụ lên — OpenSearch GET / trả 503 lúc đầu, security chưa init xong; ollama
  pull OK; clone 82bf3ac + dữ liệu khớp + vá Neo4j đã áp). CELL 5 pip trả
  exit 1, CELL 7 còn thiếu 24 module, import chết ở `No module named 'lingua'`.
- Nguyên nhân: CELL 5 cài ~40 gói trong 1 lệnh pip duy nhất, trong đó có
  `picologging` (không có wheel cp313, build sdist lỗi) và `levenshtein` —
  pip nguyên tử nên 1 gói lỗi là cả đợt không cài được gì (freeze không có
  haystack/neo4j/qdrant). CELL 7 cũng cài gộp 1 lệnh và NEED còn chứa
  picologging/levenshtein nên cũng hỏng theo.
- **Sửa (notebook local):** CELL 5 bỏ picologging + levenshtein; cài họ
  haystack ghim phiên bản trong 1 lệnh, các gói còn lại cài từng gói, ghi
  marker chỉ khi họ haystack OK. CELL 7: NEED ghim haystack + thêm 3
  submodule document_stores (elasticsearch/opensearch/weaviate), bỏ
  picologging/levenshtein, cài từng gói.
- Trên runtime đang chạy: cell vá cài họ haystack ghim + từng gói còn lại +
  vòng lặp import (map module→gói, tối đa 25 lần, trùng 2 lần thì dừng) rồi
  đi tiếp CELL 8→13.

## Sửa 27/11/2026 (13) — circular import trong repo, vào bằng `src.utils` trước

- Sau sửa (12): pip cài đủ hết (haystack exit 0, từng gói không lỗi nào),
  nhưng import chết: `cannot import name 'AbstractDatabaseConnection' from
  partially initialized module 'src.db_drivers.utils'`.
- Nguyên nhân (truy từ code clone): vòng lặp thật trong repo —
  `db_drivers/utils.py` (dòng 7–8) import `src.utils.*` → `utils/__init__`
  import `task_solver` → `task_solver.py:16` import `db_drivers.kv_driver`
  → `kv_driver/utils.py` cần `AbstractDatabaseConnection` từ
  `db_drivers.utils` (định nghĩa ở dòng 158, chưa chạy tới). Vào bằng cửa
  `src.utils` trước thì `db_drivers.utils` chạy trọn (2 import ở dòng 7–8
  chỉ cần submodule `errors`/`data_structs`, không cần `__init__` xong)
  nên vòng lặp tự giải. Đêm 26/11 import qua được là do thứ tự vào khác.
- **Sửa:** CELL 7 thêm `import src.utils` trước `from src import ...`.
  Trên runtime đang chạy: restart kernel (dịch vụ + gói đã cài giữ nguyên)
  rồi chạy cell thử import theo thứ tự này, qua thì đi tiếp CELL 8→13.

## Sửa 27/11/2026 (14) — thiếu `pysqlite3` trong danh sách cài

- Sau sửa (13): qua được circular import, dừng ở
  `ModuleNotFoundError: No module named 'pysqlite3'` —
  `ChromaVectorConnector.py:16` chạy `__import__('pysqlite3')` ngay khi
  import (repo import eager mọi vendor connector). Đêm 26/11 gói này được
  cài trong chuỗi cell vá nhưng chưa ghi vào notebook.
- **Sửa:** CELL 5 thêm `pysqlite3==0.5.4` (ghim theo requirements của repo),
  CELL 7 NEED thêm `('pysqlite3', 'pysqlite3==0.5.4')`. Trên runtime đang
  chạy: restart kernel + cell vòng lặp import (map có pysqlite3, thử lại
  lần 2 thì chuyển `pysqlite3-binary`) rồi đi tiếp CELL 8→13.

## Sửa 27/11/2026 (15) — qdrant-client phải khớp phiên bản server

- Sau sửa (14): IMPORT SRC OK, CELL 8 cấu hình OK. CELL 9 (Memorize) chết
  ngay lúc khởi tạo MemPipeline, 0/20 docs: Qdrant server 1.20.2 không tương
  thích qdrant-client 1.19.0 (pip tự phân giải bản cũ do ràng buộc phụ
  thuộc; ghim của repo là 1.16.0 cũng không khớp server 1.20.2 ở CELL 2).
- **Sửa:** CELL 5 + CELL 7 ghim `qdrant-client==1.20.2` (khớp binary server
  CELL 2 tải). Trên runtime đang chạy: nâng cấp client, restart kernel
  (CELL 11 QA chạy trong kernel nên phải nạp lại bản mới), chạy lại cell
  vòng lặp import rồi CELL 9→13.

## Sửa 27/11/2026 (16) — `qdrant-client==1.20.2` không tồn tại trên PyPI

- Cell nâng cấp ở sửa (15) trả exit 1: kiểm tra PyPI trực tiếp cho thấy
  qdrant-client chỉ có bản 1.20.0 trong dòng 1.20.x (cũng là bản mới nhất);
  thông báo lỗi của server gợi ý "1.20.2" nhưng đó là số phiên bản server,
  không có client tương ứng. Client 1.20.0 hỗ trợ server 1.20.x (cùng minor).
- **Sửa:** CELL 5 + CELL 7 đổi ghim thành `qdrant-client==1.20.0`. Trên
  runtime đang chạy: cài 1.20.0 (in đuôi log pip nếu lỗi), restart kernel,
  chạy lại cell vòng lặp import rồi CELL 9→13.

## Ghi 27/11/2026 (17) — Colab hết quota GPU, notebook sạch đã sẵn trên Drive

- 13:21 Colab ngắt runtime (VM mất). Tải notebook sạch lên Drive mới
  (drive/1Dr-KzJV4h0l9hIhnGnXKQiOcbLMsT-OT, T4 đã chọn sẵn) nhưng Connect
  bị từ chối: "You cannot currently connect to a GPU due to usage limits in
  Colab" — tài khoản hết quota GPU miễn phí sau ~1h49m dùng. Chờ quota reset
  (thường vài tiếng đến ~1 ngày) rồi chạy từ CELL 1, không cần tải lại.

(18) Kaggle Version #1 (29/11 20:21) FAILED at CELL 3 after 514.7s: the Kaggle port stripped `sudo` from the demo-cert install line, leaving `|| -u opensearch bash ...` (rc=127, "-u: not found"). Fix: use `runuser -u opensearch --` in both that line and the OpenSearch Popen line (was still `sudo -u`). Patched in kaggle-personalai-p1.ipynb cell 5, validated (JSON + compile all code cells), relaunched as new version.
