# P0 — Bản nháp stack tối thiểu cho PersonalAI 2.0 (DRAFT, chưa chạy)

Ngày viết: 22/11/2026 (chuẩn bị trước cho Tuần 1, 28/11–4/12/2026). Trạng thái: **bản nháp,
chưa từng chạy** — P0 phải kiểm chứng từng service lên được và pipeline kết nối được
trước khi dùng cho P1.

## 1. Căn cứ (chỉ đọc text, không chạy code trong repo)

| Nguồn đã đọc | Dùng để làm gì |
|---|---|
| `personalai-repo/deployment/docker-compose.yaml` (HEAD fb65119, 15 service) | Danh sách đầy đủ service, image, cổng, tài nguyên của file gốc |
| `personalai-repo/notebooks/kg_building/docker-compose.yaml` | Stack KG-building của chính tác giả — chỉ 9 service (7 service dữ liệu + 2 UI), là bằng chứng tác giả tự dùng tập con, không dùng đủ 15 service |
| `personalai-repo/notebooks/kg_building/create/kgconn_params.yaml` | Vendor pipeline thực sự chọn: neo4j (graph), qdrant (dense), opensearch (BM25), mongo (KV bền vững), redis (KV RAM), sqlite (inference stats, file local) |
| `personalai-repo/src/db_drivers/*/connectors/configs.py` | Cổng/host mặc định code kết nối: neo4j 7680, qdrant 6333, opensearch 9200, mongo 27017, redis 6380 |
| `personalai-repo/deployment/workspace.Dockerfile` | Ảnh workspace build được từ Dockerfile (base nvidia/cuda:12.2.0, Python 3.11, torch cu121) — không bắt buộc phải pull |
| `prep-2026-11-22/evidence/02-personalai-compose.md` | Phân tích file compose gốc (15 service, limits 184 GB / reservations 100 GB, thiếu `.env`) |

## 2. Lưu ý về commit: bản nháp nhắm tới 82bf3ac, nhưng đọc từ bản clone fb65119

- **Mục tiêu:** draft này nhắm tới commit `82bf3ac` (12/10/2026) — commit đã kiểm chứng
  ngày 12/11/2026.
- **Thực tế đọc được:** bản clone trên tay là HEAD `fb65119` (21/11/2026, "quick fix").
  Lần kiểm chứng 12/11 đếm **14** service, lần đếm lại 22/11 đếm **15** service — chưa rõ
  là do đếm thiếu hay file đổi theo commit 21/11.
- **P0 phải làm, trước khi dùng bản nháp này:**
  1. Checkout đúng commit đã chọn (`git checkout 82bf3ac` để pin, hoặc giữ `fb65119`).
  2. Diff 3 file sau giữa 2 commit: `deployment/docker-compose.yaml`,
     `notebooks/kg_building/docker-compose.yaml`,
     `notebooks/kg_building/create/kgconn_params.yaml`. Nếu diff chỉ là service thừa/thiếu
     không liên quan tới 6 service giữ lại thì dùng bản nháp này như-is; nếu không thì
     chỉnh lại theo diff.
  3. Nếu dùng HEAD `fb65119` thay vì pin `82bf3ac`, kiểm chứng lại thêm:
     `deployment/workspace.Dockerfile`, `deployment/raw_requirements.txt`,
     `src/db_drivers/*/configs.py` (cổng mặc định), và chạy lại checklist ở §7.

## 3. Service giữ lại (6 service mặc định)

| Service | Vai trò trong pipeline | Image (giữ nguyên file gốc) | Cổng host | RAM limit / reservation (nháp) |
|---|---|---|---|---|
| neo4j | Graph DB: lưu đồ thị tri thức (object/thesis/episodic vertices) | neo4j:5.21.0-enterprise | 7474, 7680 | 4G / 1G |
| qdrant | Vector DB dense: embedding nodes + triplets (dim 1024, metric Dot) | qdrant/qdrant (không pin — xem §6) | 6333, 6334 | 4G / 1G |
| opensearch | Vector DB sparse BM25: entity grounding | opensearchproject/opensearch:2.11.0 | 9200, 9600 | 4G / 1G |
| mongo | KV cache bền vững + lưu trữ phụ | mongo:7.0.9 | 27017 | 2G / 512M |
| redis | KV cache RAM (sorted/hash node pairs) | redis:latest (không pin — xem §6) | 6380 | 1G / 256M |
| ollama | LLM local (Qwen2.5-7B, `ollama pull qwen2.5:7b`, ~4,7 GB) | ollama/ollama:0.24.0 | 11434 | 8G / 2G |

Tổng limits: **23 GB**; tổng reservations: **5,75 GB**. Reservations mới là con số quyết
định khi lập lịch — máy 16 GB RAM chạy được tập này; máy 8 GB thì không (xem phương án
dự phòng ở §5).

- **Cổng:** dùng cổng chuẩn của file gốc, khớp cổng mặc định trong code
  (`DEFAULT_NEO4J_CONFIG` port 7680, `DEFAULT_QDRANT_CONFIG` 6333,
  `DEFAULT_OPENSEARCH_CONFIG` 9200, `DEFAULT_MONGOKV_CONFIG` 27017,
  `DEFAULT_REDISKV_CONFIG` 6380). Chú ý redis: code kết nối cổng host **6380**, compose
  gốc map `6380:6379` — bản tối thiểu giữ đúng ánh xạ này.
- **Ollama:** file gốc map `11437:11434`; bản tối thiểu dùng `11434:11434` (cổng chuẩn
  của Ollama). Khi chạy pipeline, trỏ client Ollama tới `localhost:11434`.
- **kgconn_params.yaml:** file tham số gốc của tác giả dùng cổng khác (neo4j 7714,
  qdrant 6335, opensearch 9210, mongo 27044, redis 6406, ollama 11437) — các số đó đều
  ghi "TO CHANGE" theo từng máy. Khi dùng stack tối thiểu, sửa các cổng đó trong bản
  `kgconn_params.yaml` của lần chạy về đúng cổng ở bảng trên.
- **Qdrant GPU:** file `notebooks/kg_building/docker-compose.yaml` của tác giả dùng ảnh
  `qdrant/qdrant:gpu-nvidia-latest` + `QDRANT__GPU__INDEXING=1`. Bản tối thiểu theo file
  `deployment/` dùng ảnh thường (indexing bằng CPU). Hệ quả: build index chậm hơn, không
  mất tính năng. Nếu máy có GPU và muốn indexing nhanh thì đổi image + biến môi trường
  theo file kg_building.

## 4. Service bỏ (9 service) — bỏ cái gì, mất cái gì

| Service (file gốc) | Vì sao bỏ | Mất gì |
|---|---|---|
| blazegraph | Backend graph thay thế; config KG-build chọn neo4j | Không mất tính năng P1/P2. Mất khả năng đổi graph vendor sang Blazegraph mà không sửa config |
| falkordb | Backend graph thay thế; config chọn neo4j | Như trên (đổi vendor FalkorDB) |
| elasticsearch | Backend vector thay thế; config chọn qdrant (dense) + opensearch (BM25) | Mất khả năng đổi vector vendor sang Elasticsearch |
| weaviate | Backend vector thay thế | Mất khả năng đổi vector vendor sang Weaviate |
| milvus | Đã bị comment trong file gốc (không chạy) | Không mất gì |
| mysql | Table driver cho metrics/thí nghiệm; pipeline memorize/QA không dùng (inference stats dùng SQLite file local) | Mất DB metrics của repo; P1/P2 không cần |
| postgresql | Như mysql | Như trên |
| ollama_metrics_proxy | Proxy metrics cho Ollama (quan sát) | Mất endpoint metrics Ollama; không ảnh hưởng QA |
| empty_workspace | Container dev trống của tác giả | Không mất gì |
| mongo_ui, redis_ui | Web UI xem dữ liệu (chỉ có trong file kg_building) | Mất giao diện xem Mongo/Redis; kiểm tra bằng CLI thay thế |

## 5. Service `workspace` — tùy chọn, không chạy mặc định

- `workspace` (ảnh cá nhân `m.menschikov/workspace:v13`) chỉ là **môi trường dev của tác
  giả** (base nvidia/cuda:12.2.0, Python 3.11, torch cu121, nltk), không phải một thành
  phần của pipeline. Trong bản tối thiểu nó nằm trong profile `workspace`.
- **Lựa chọn 1 (khuyến nghị thử trước):** build từ `deployment/workspace.Dockerfile`
  (`docker compose --profile workspace build workspace`) — không cần pull ảnh cá nhân.
  Build sẽ tải torch CUDA (nặng, vài GB) — chỉ làm sau khi đã chốt tập tối thiểu chạy được.
- **Lựa chọn 2:** bỏ qua container, chạy code pipeline trực tiếp trên máy host trong venv
  (Python 3.11 + `deployment/raw_requirements.txt` + torch). Code pipeline là Python
  thuần, không bắt buộc phải chạy trong container.
- **GPU:** file gốc đặt trước thiết bị NVIDIA cho `workspace`. Bản tối thiểu đã gỡ đặt
  trước GPU (khối GPU comment sẵn để bật lại). Máy không có GPU vẫn chạy được workspace
  bằng CPU (chậm hơn ở bước encode embedding — bước này dùng Ollama/model local).
- **network_mode: host:** giữ nguyên từ file gốc. Trên Docker Desktop macOS/Windows,
  host networking không hoạt động như trên Linux — nếu gặp lỗi kết nối giữa workspace và
  các service thì đổi sang network bridge mặc định và dùng tên service làm hostname.

## 6. Các điểm đã biết trong file gốc — bản tối thiểu xử lý thế nào

1. **15 service, reservations 100 GB RAM** → chỉ còn 6 service, reservations 5,75 GB.
   Vẫn cần kiểm chứng ở P0 với RAM máy thật (đang chờ thông tin máy).
2. **Thiếu file `.env`** (mọi volume dùng `${VAR}` không có giá trị mặc định) → mọi biến
   trong bản tối thiểu đều có giá trị mặc định `${VAR:-./volumes/<tên>}` nên
   `docker compose up` chạy được ngay cả khi thiếu `.env`. File `.env.example` đi kèm để
   ghi đè khi cần.
3. **3 image cá nhân chưa kiểm chứng pull** (`workspace:v13`, `empty_workspace:v1`,
   `ollama_metrics_proxy:v1`) → chỉ `workspace` còn lại (dạng profile tùy chọn, build từ
   Dockerfile thay vì pull); 2 image còn lại đã bỏ.
4. **2 service bắt buộc GPU NVIDIA** (`workspace`, `ollama_agent`) → đã gỡ đặt trước GPU;
   Ollama chạy CPU được (P1 khói thử 20 câu chấp nhận được); bật lại khối GPU khi máy có GPU.
5. **3 image không pin version** (`falkordb:latest`, `qdrant/qdrant`, `redis:latest`) →
   `falkordb` đã bỏ; `qdrant` và `redis` giữ nguyên không pin như file gốc (giữ đúng
   hành vi gốc để tránh lệch thêm) — P0 nên ghi lại digest thực tế sau lần pull đầu tiên
   (`docker images --digests`) và pin vào compose nếu muốn tái hiện chính xác.
6. **Neo4j Enterprise + `NEO4J_ACCEPT_LICENSE_AGREEMENT=yes`** → giữ nguyên như file gốc.
   Chưa kiểm chứng điều khoản dùng Enterprise cho mục đích học tập; phương án thay thế
   CHƯA kiểm chứng là `neo4j:5.21.0-community` (cùng dòng 5.21, giao thức Bolt/Cypher
   tương thích ở mức pipeline dùng) — P0 thử community trước, nếu connector báo lỗi
   thiếu tính năng Enterprise thì quay lại Enterprise.

## 7. Phương án dự phòng nếu Docker không chạy được (ghi sẵn, chưa thử)

Code có sẵn các driver **in-memory** không cần service ngoài: `inmemory_graph`,
`inmemory` (dense vector), `inmemory_bm25`, `InMemoryKVConnector`, `InMemoryTableConnector`
(xem `src/db_drivers/*/configs.py`). Nếu Docker trên máy cá nhân lỗi ở P0, P1 khói thử
(20 tài liệu / 20 câu) có thể chạy với toàn bộ driver in-memory + Ollama trên host —
đánh đổi: dữ liệu không bền vững giữa các lần chạy (lưu trên đĩa qua `save_on_disk=True`
theo config mặc định) và không đo được hiệu năng của backend thật. Đây là phương án
chữa cháy cho P1, **không** thay thế P2 (100 câu cần backend thật để đo tốc độ xây đồ
thị và latency).

## 8. Checklist kiểm chứng ở P0 (làm theo thứ tự, dừng khi lỗi)

1. Checkout commit đã chọn (82bf3ac để pin, hoặc fb65119) và diff 3 file ở §2.
2. Copy `docker-compose.minimal.yml` + `.env.example` (đổi thành `.env.minimal`) vào
   `personalai-repo/deployment/`.
3. `docker compose -f docker-compose.minimal.yml --env-file .env.minimal up -d`
   (6 service; KHÔNG dùng profile workspace ở bước này).
4. Kiểm tra từng service: `docker ps`, cổng (7474, 6333, 9200, 27017, 6380, 11434),
   log (`docker logs <tên>`), và `curl` các endpoint (Neo4j browser, Qdrant dashboard).
5. `ollama pull qwen2.5:7b` (4,7 GB) rồi `ollama list`; thử 1 câu hỏi qua API Ollama.
6. Sửa cổng trong `kgconn_params.yaml` của lần chạy về đúng cổng §3; chạy notebook/script
   ví dụ kèm repo (khói thử tối thiểu) — nghiệm thu P0 là có 1 trace chạy được.
7. Ghi lại: digest image thực tế đã pull, RAM/CPU đo được, mọi lỗi và cách sửa, vào
   nhật ký P0. Nếu service nào không lên được thì dừng ở đó, không nhảy sang P1.

## 9. Câu hỏi mở (chưa có đáp án, không chặn việc viết nháp này)

- Cấu hình máy cá nhân (RAM/GPU/OS/Docker Desktop?) — PENDING, hỏi Triệu sau (quyết
  22/11 20:25). Quyết định RAM limit cuối cùng và có dùng GPU không.
- Ảnh `m.menschikov/workspace:v13` pull được không, build từ Dockerfile mất bao lâu —
  chỉ biết ở P0.
- File compose ở commit 82bf3ac có đúng 14 service như lần đếm 12/11 không, service
  thứ 15 xuất hiện ở commit nào — chỉ biết sau khi diff ở P0.
- Điều khoản dùng Neo4j Enterprise cho khóa luận sinh viên — chưa kiểm chứng.
