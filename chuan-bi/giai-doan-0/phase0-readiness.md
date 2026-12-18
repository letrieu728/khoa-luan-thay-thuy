# Giai đoạn 0 — Báo cáo sẵn sàng (Phase 0 Readiness)

- **Ngày làm:** 22/11/2026, buổi tối (+07). Toàn bộ $0, không GPU, không tốn tiền, không pull image Docker, không ghi lên GitHub, không gửi email.
- **Phạm vi:** chuẩn bị cho kế hoạch 3 tài liệu của Lê Quốc Triệu (PersonalAI 2.0, TKG-Thinker, luận án TS. Nguyễn Thị Thùy Anh).
- **Thư mục làm việc:** `prep-2026-11-22/` — mọi clone/tải về đều nằm trong đó; không sửa file nào ngoài thư mục này.
- **Modal: KHÔNG KIỂM TRA.** Theo quyết định của Triệu ngày 22/11 20:22 (không dùng Modal nữa, chuyển toàn bộ sang công nghệ miễn phí), mục C cũ (kiểm tra token/số dư Modal) đã bị dừng trước khi chạy. Không một lệnh Modal nào được chạy trong phiên này; báo cáo này không đưa ra kết luận nào về trạng thái token hay số dư Modal, và không nhắc Modal như một phương án chạy.
- **Lưu vết bằng chứng:** mọi kết luận dưới đây đều trích dẫn file bằng chứng trong `prep-2026-11-22/evidence/`. Quy tắc này được đặt ra ngày 22/11 20:25.

## §0. Ghi chú về phương pháp (quan trọng — đọc trước)

Trong lúc làm việc, một cảnh báo an ninh hệ thống gắn với kết quả clone repo: nội dung repo lạ có thể chạy code khi xử lý thông thường. Vì vậy, sau thời điểm nhận cảnh báo:

- Không chạy thêm bất kỳ lệnh git hay package-manager nào bên trong thư mục repo đã clone (kể cả `git log/status/diff`).
- Không chạy, import, build hay mở bằng editor bất kỳ file nào trong repo; chỉ đọc text bằng công cụ đọc file thuần túy (không thực thi).
- Các lệnh `find/du/sha256sum/ls` dùng để lập danh sách và hash là thao tác đọc, không thực thi nội dung repo.
- Hai lệnh `git clone` và hai lệnh `git log -1` lấy HEAD SHA đã chạy TRƯỚC khi cảnh báo tới; kết quả của chúng được giữ lại dưới dạng bản ghi (evidence/00, 01) chứ không chạy lại.
- Không có code nào trong repo được thực thi trong Giai đoạn 0. Mọi "xác minh lỗi" đều là đọc file, không phải chạy script.

---

## A. PersonalAI 2.0

### A1. Clone repo — FAIL (HEAD đã đổi so với lần kiểm chứng 12/11)
- **Bằng chứng:** `evidence/00-clone-personalai.log`
- Lệnh: `git clone --depth 1 https://github.com/Dzigen/PersonalAI personalai-repo` — exit 0, 3.211 file, 308 MB.
- HEAD thực tế: `fb6511983dedee393713128ccf03a630547b52f0`, ngày 2026-11-21, commit "quick fix".
- Kỳ vọng theo kiểm chứng 12/11/2026: HEAD `82bf3ac`, ngày 12/10/2026.
- **Kết luận:** repo đã có commit mới sau lần kiểm chứng. Commit `82bf3ac` không còn là HEAD; việc nó còn tồn tại trong history hay không CHƯA kiểm tra (cần fetch SHA đó — để dành cho P0, làm cẩn thận). Nếu cần tái hiện đúng trạng thái đã kiểm chứng ngày 12/11, P0 phải pin commit `82bf3ac` rõ ràng, hoặc kiểm chứng lại HEAD mới `fb65119` trước khi xây dựng tiếp.

### A2. docker-compose.yaml — FAIL (stack nguyên bản không chạy được trên máy cá nhân)
- **Bằng chứng:** `evidence/02-personalai-compose.md` (đọc từ `personalai-repo/deployment/docker-compose.yaml`)
- Đếm lại ngày 22/11: **15 service đang hoạt động** (milvus đã bị comment). Lần kiểm chứng 12/11 đếm 14 — chênh 1 service (có thể do đếm thiếu hoặc file đổi theo commit 21/11).
- Image từng service (xem bảng đầy đủ trong evidence/02). Điểm cần chú ý:
  - `neo4j:5.21.0-enterprise` — bản Enterprise, cần chấp nhận licence.
  - 3 image cá nhân của tác giả: `m.menschikov/workspace:v13`, `m.menschikov/empty_workspace:v1`, `m.menschikov/ollama_metrics_proxy:v1` — khả năng pull chưa kiểm chứng (không pull trong Giai đoạn 0).
  - 3 image không pin version: `falkordb/falkordb:latest`, `qdrant/qdrant`, `redis:latest`.
  - 2 service bắt buộc GPU NVIDIA: `workspace` và `ollama_agent` (đặt trước thiết bị nvidia).
- Tổng tài nguyên khai báo trong file: giới hạn (limits) **184 GB RAM**, đặt trước (reservations) **100 GB RAM**, **51 CPU**.
- Không có file `.env` trong `deployment/`; mọi đường dẫn volume dùng `${VAR}` không có giá trị mặc định — `docker compose up` sẽ lỗi nếu thiếu `.env`.
- **Kết luận:** không có máy cá nhân thông thường nào chạy được nguyên file compose này. P0 bắt buộc phải định nghĩa một tập tối thiểu (ví dụ chỉ neo4j + qdrant + ollama, hoặc ít hơn) và ghi lại; mô tả "6 thành phần" trong bài báo không khớp file này.

### A3. DVC remote — FAIL (không lấy được dữ liệu qua DVC)
- **Bằng chứng:** `evidence/03-dvc-config.txt`
- `.dvc/config` đặt remote mặc định là `gdrive_storage` nhưng KHÔNG định nghĩa URL cho nó ở bất cứ đâu trong `.dvc/` (thư mục chỉ có đúng 1 file `config`, không có `config.local`). `dvc pull` với remote mặc định không thể chạy.
- Remote duy nhất có URL là `megatron_storage`: `ssh://m.menschikov@10.16.88.76/mnt/data/personalai_dvc_storage` — IP 10.16.88.76 là IP nội bộ (RFC1918) của tác giả.
- Kiểm tra truy cập 22/11 20:25 +07: `timeout 10 nc -vz 10.16.88.76 22` → `connect to 10.16.88.76 port 22 (tcp) failed: Operation not permitted`, exit 1.
- DVC chưa cài trên VM này (`which dvc` không thấy).
- **Kết luận:** dữ liệu DVC không lấy được. Phương án B giữ nguyên: tự dựng tập con HotpotQA từ file CSV HuggingFace (A5) hoặc từ notebook tiền xử lý trong repo, và ghi rõ sự thay thế này trong báo cáo.

### A4. Docker trên VM này — FAIL (không có Docker, không có GPU)
- **Bằng chứng:** `evidence/08-vm-environment.log`
- `docker --version` → `command not found`; `docker compose version` → `command not found`.
- `nvidia-smi` → `command not found`. VM: 4 CPU, RAM 7,7 GB (chỉ còn ~0,8 GB trống lúc kiểm tra), đĩa trống 140 GB, Python 3.12.3.
- **Kết luận:** VM này chỉ dùng để giữ code, đọc file và chạy các kiểm tra nhẹ. Mọi pha cần Docker/GPU phải chạy ở nơi khác (xem §C).

### A5. Dataset HuggingFace dzigen/PAI-2_PreprocessedBenchmarks — PASS
- **Bằng chứng:** `evidence/04-hf-dataset-api.log`, `evidence/04-hf-tree-root.json`, `evidence/04-hf-tree-hotpotqa.json`, `evidence/05-hotpotqa-csv.txt`
- API tree gốc trả HTTP 200: 5 thư mục (`2wikimultihopqa_dev`, `hotpotqa_distractor_validation`, `musique_validation`, `natural_questions_train`, `trivia_qa_rcwikipedia_validation`) + `.gitattributes`, `README.md`.
- Thư mục HotpotQA trả HTTP 200, gồm: `qa_pairs.csv` 232.177 byte, `relevant_contexts.csv` 1.752.262 byte, `stats.json` 292 byte, `tmp_hotpotqa_cntx.csv` 6.333.869 byte.
- Đã tải 1 file: `hotpotqa_qa_pairs.csv` — 232.177 byte, khớp đúng kích thước API báo; SHA-256 `817f2c236142dc8e8158359a77a86841559d6c559378162855f2971a2cb6d6fe`; 2.001 dòng (header `answer,question,qa_idx` + 2.000 cặp hỏi–đáp); nội dung đọc được, đúng định dạng.
- **Kết luận:** dataset viewer hỏng không cản trở — đọc trực tiếp CSV hoàn toàn được. File lưu tại `prep-2026-11-22/hotpotqa_qa_pairs.csv`.

---

## B. TKG-Thinker

### B1. Clone repo — PASS (HEAD khớp đúng commit đã kiểm chứng)
- **Bằng chứng:** `evidence/01-clone-tkg.log`
- Lệnh: `git clone --depth 1 https://github.com/carryTatum/TKG-Thinker tkg-repo` — exit 0, 226 file, 3,7 MB.
- HEAD: `dde197cb0d7d753398144b213990bde0a2ebf679`, ngày 2026-09-08, "Update README.md" — khớp đúng kỳ vọng 12/11.
- Thư mục gốc: `README.md`, `image.png`, `instruction.txt`, `llm_agent/`, `retriever/`, `scripts/`, `verl/`. Không có `requirements.txt`, không có `LICENSE`, không có thư mục `data/`.

### B2. Kiểm chứng lại 5 lỗi đã biết — PASS (cả 5 đều xác nhận còn tồn tại)
- **Bằng chứng:** `evidence/06-tkg-bugs.md` (trích nguyên văn từng file)
- **(1) CONFIRMED — sai tên file retriever.** `scripts/retrieval_launch.sh` gọi `retriever/tkg_retriever.py`, nhưng `retriever/` chỉ có `index_builder.py` và `tkg_retriever_sever.py` (chữ "sever" — lỗi chính tả của "server"). Không tồn tại file `tkg_retriever.py`.
- **(2) CONFIRMED — lệch đường dẫn index/corpus, bge vs e5.** `build_index_bge.sh` dùng corpus `data/multitq/corpus_full.jsonl`, ghi index vào `data/multitq/index_full/bge`, retriever bge-m3; `retrieval_launch.sh` lại đọc index ở `data/multitq/index_full/e5` (`e5_Flat.index`), corpus ở `data/multitq/index_full/corpus_full.jsonl`, retriever e5-base-v2. Hai script không khớp nhau ở cả thư mục index lẫn đường dẫn corpus. (Điểm cộng: các tham số `--index_path/--corpus_path/--topk/--retriever_model/--faiss_gpu` của launch script khớp đúng argparse của `tkg_retriever_sever.py`; retriever hardcode `retrieval_method="e5"`, pooling `mean`.)
- **(3) CONFIRMED — không có script build index cho e5.** `scripts/` chỉ có đúng 4 file: `build_index_bge.sh`, `retrieval_launch.sh`, `test_grpo_multitq_qwen.sh`, `train_grpo_tkg.sh`. Việc khắc phục dễ: `index_builder.py` nhận `--retrieval_method` và bảng `MODEL2POOLING` có sẵn `"e5": "mean"`, nên chỉ cần chép `build_index_bge.sh` và đổi tên retriever/model/thư mục đích (đồng thời sửa đường dẫn corpus cho khớp launch script). Lưu ý: `index_builder.py` đặt `HF_HUB_OFFLINE=1` và load model `local_files_only=True` — model e5 phải được tải về máy trước (ví dụ vào `$PROJECT_ROOT/model/e5-base-v2`).
- **(4) CONFIRMED — train script lệch bài báo.** `train_grpo_tkg.sh`: `BASE_MODEL='Qwen/Qwen2.5-7B'` (bản base; bài báo dùng bản Instruct); `retriever.topk=10` (bài báo: 15); `trainer.n_gpus_per_node=8`; 80 training steps; batch 256. Hệ số reward khớp bài báo (0,2 / 0,1 / 0,1). Thêm: script dùng `trainer.logger=['wandb']` — cần tài khoản W&B; trên nền tảng miễn phí phải chuyển logger sang console hoặc tắt.
- **(5) CONFIRMED — test script có placeholder rỗng.** `test_grpo_multitq_qwen.sh`: `BASE_MODEL="$PROJECT_ROOT/verl_checkpoints/"` (một thư mục, không phải checkpoint); `EXPERIMENT_NAME=''` (rỗng; file log sẽ thành `.log`); `trainer.total_training_steps=400` trong một lần chạy `val_only=true`. Điểm đúng: test script dùng `retriever.topk=15` và reward bằng 0 (đúng cho eval).

### B3. Nguồn tải MULTITQ chính thức — PASS (truy cập được cả 2 nguồn; giấy phép UNKNOWN)
- **Bằng chứng:** `evidence/07-multitq-checks.log`, `evidence/07-multitq-github.json`, `evidence/07-multitq-hf.json`, `evidence/07-multitq-hf-tree.json`
- GitHub (repo gốc của dataset, theo bài báo MULTITQ): `https://github.com/czy1999/MultiTQ` — API trả HTTP 200; kích thước repo 95.091 KB (~93 MB); nhánh mặc định `main`; cập nhật lần cuối 2026-11-10. **Giấy phép: không khai báo** (trường license của GitHub API là `None`).
- HuggingFace (bản mirror): `https://huggingface.co/datasets/chenziyang/MultiTQ` — API trả HTTP 200; **giấy phép: không khai báo** (cardData.license là `None`); gồm `train.json` 136.586.564 byte (~130 MB), `dev.json` 20.317.458 byte, `test.json` 19.266.816 byte.
- README của TKG-Thinker không ghi URL tải MULTITQ và không có hướng dẫn chuẩn bị dữ liệu — đây là một thiếu sót của repo, nhưng nguồn chính thức đã xác định được ở đây.
- **Kết luận:** dùng bản HuggingFace `chenziyang/MultiTQ` cho T0 (tải trực tiếp 3 file JSON, tổng ~176 MB, không cần giải nén). Chưa tải trong Giai đoạn 0 (để dành cho T0, khi đã chốt nền tảng chạy). Giấy phép không rõ — khi công bố kết quả, ghi rõ nguồn và không khẳng định giấy phép.

### B4. Version veRL và file requirements/pin — UNKNOWN (veRL vendored, không pin)
- **Bằng chứng:** `evidence/11-verl-version.txt`
- veRL được vendored nguyên trong repo (`tkg-repo/verl/`), không phải dependency pip. File `verl/version/version` ghi `0.1` — đây là tem version nội bộ của bản copy, KHÔNG xác định được upstream veRL release/commit nào.
- Không có `requirements.txt`, `setup.py` hay pin version nào trong repo. README Step 1 cài đặt không pin: `pip install torch transformers datasets faiss-gpu fastapi uvicorn pydantic ray hydra-core omegaconf tqdm numpy` (conda python=3.10).
- **Kết luận:** tính tái hiện môi trường của Tier B phụ thuộc vào việc pin bộ version đang chạy được tại thời điểm T0 và ghi lại, không dựa vào bất kỳ version nào repo khai báo. Đây là một việc của T0, không chặn Tier A (Tier A chỉ cần retriever + model nền, không cần veRL).

---

## C. Nền tảng miễn phí (thay cho mục C cũ về Modal)

### C1. Google Colab (miễn phí) — đánh giá: DÙNG ĐƯỢC cho Tier A và tuần 5, KHÔNG dùng được cho stack PersonalAI
- **Bằng chứng:** `evidence/09-free-platform-limits.md`
- GPU: NVIDIA T4 15–16 GB VRAM khi có — KHÔNG đảm bảo; lúc cao điểm có thể chỉ được CPU. Phiên tối đa 12 giờ; ngắt sau ~90 phút không tương tác; đóng trình duyệt là dừng chạy (chỉ gói Pro+ chạy nền tới 24 giờ).
- Hạn mức GPU/tuần: Google không công bố con số cố định; các hướng dẫn đo được khoảng 15–30 GPU-giờ/tuần, bị bóp khi dùng nhiều.
- RAM hệ thống ~12 GB. Không có Docker daemon; không host server/API thường trực ở gói miễn phí.
- **Kết luận:** Tier A (đánh giá 200 câu, chạy theo batch, lưu kết quả ra Drive) vừa trong 1 phiên 12 giờ. Tuần 5 (KGC mini) cũng vừa. Stack PersonalAI KHÔNG chạy được trên Colab (cần Docker). Tier B mini-GRPO trên Colab là rủi ro cao (veRL + vLLM + 7B trên 1 T4 16 GB, phiên 12 giờ, GPU không đảm bảo) — chỉ thử sau khi đã đo Tier A và chỉ khi Kaggle không dùng được.

### C2. Kaggle Notebooks (miễn phí) — đánh giá: LỰA CHỌN TỐT NHẤT cho Tier B và tuần 5
- **Bằng chứng:** `evidence/09-free-platform-limits.md`
- **Đính chính quan trọng so với giả định trong nhiệm vụ:** GPU P100 đã bị Kaggle cho nghỉ hưu ngày 15/09/2026. GPU miễn phí hiện tại là **GPU T4 x2 — hai card NVIDIA T4, mỗi card 16 GB**; notebook nào xin P100 giờ chạy trên T4 x2. Con số "phiên 9 giờ" là của TPU, không phải GPU.
- Hạn mức: ~30 GPU-giờ/tuần (chung cho cả T4 x2), reset thứ Bảy 00:00 UTC; ~20 TPU-giờ/tuần. Một lần chạy tối đa 12 giờ (TPU 9 giờ). Chế độ batch "Save & Run All (Commit)" chạy tới giới hạn 12 giờ và không cần mở tab. Tối đa 2 session cùng lúc.
- Điều kiện: tài khoản Kaggle đã xác minh số điện thoại mới mở GPU + internet; bật Internet = On để pip install/tải model; xem hạn mức còn lại bằng `kaggle quota`.
- **Kết luận:** đây là lựa chọn tốt nhất cho Tier B (mini GRPO) — hạn mức 30 giờ/tuần là con số công khai, tái diễn hàng tuần, và chế độ batch chịu được việc đóng tab. T4 x2 (2×16 GB) tốt hơn T4 đơn của Colab cho vLLM + training. Ràng buộc: một lần chạy phải vừa trong 12 giờ; tổng Tier A + Tier B + tuần 5 phải vừa trong 30 giờ/tuần, nếu không thì trải sang 2 tuần.

### C3. Máy cá nhân + Docker Desktop + Ollama — PENDING — CHỜ THÔNG TIN (không chặn các mục khác)
- **Trạng thái:** PENDING. Theo quyết định ngày 22/11 20:25, phần máy cá nhân để sau; không hỏi, không chờ cấu hình nữa trong Giai đoạn 0.
- Những gì đã biết mà không cần máy (bằng chứng: `evidence/09-free-platform-limits.md`, `evidence/02-personalai-compose.md`):
  - `ollama pull qwen2.5:7b` tải 4,7 GB (Q4_K_M, mặc định là bản instruct); chạy cần ~5,7 GB RAM ở context 8K, ~7,0 GB ở context 32K; vừa card 8 GB; Ollama gợi ý 16 GB RAM.
  - Nhưng riêng model chỉ là một phần: file compose đặt trước tổng cộng 100 GB RAM cho đủ stack, nên máy cá nhân KHÔNG THỂ chạy nguyên compose — P0 phải định nghĩa tập tối thiểu (xem A2). Tập tối thiểu nào vừa thì phụ thuộc vào RAM máy — chưa biết.
  - Các service trong tập tối thiểu đều có bản binary/tarball chạy không cần Docker (Neo4j, Qdrant, MongoDB, Redis, OpenSearch, Ollama đều phát hành binary), nên "không có Docker Desktop" không phải là chặn tuyệt đối — nhưng việc dựng bằng binary tốn công hơn và phải làm thủ công ở P0.
- **Câu hỏi sẽ hỏi Triệu sau (đừng hỏi bây giờ):**
  1. Máy cá nhân dùng hệ điều hành gì (Windows / macOS / Linux), RAM bao nhiêu GB, có GPU rời không (model nào, VRAM bao nhiêu)?
  2. Đã cài Docker Desktop chưa? Nếu chưa, có muốn cài không (cần quyền admin + WSL2 trên Windows)?
  3. Dung lượng đĩa trống bao nhiêu (model + dữ liệu + image Docker cần tối thiểu ~30–50 GB)?
  4. Máy có thể chạy xuyên đêm không (P1/P2 chạy graph nhiều giờ), hay chỉ chạy theo phiên ngắn?

### C4. VM này — KHÔNG chạy được pha nào cần GPU/Docker
- Bằng chứng: `evidence/08-vm-environment.log` (xem A4). VM chỉ làm nơi giữ code, đọc tài liệu và chạy kiểm tra nhẹ.

---

## D. Luận án Tiến sĩ — PASS (file còn nguyên, khớp đúng bản đã đọc)
- **Bằng chứng:** `evidence/10-thesis-pdf.txt` (và `evidence/08-vm-environment.log`)
- File: `../AnhNTT_Luan-an_27-11-2025.pdf` — 3.249.856 byte, khớp đúng kích thước file đính kèm Gmail ngày 10/11/2026; PDF 1.7, 153 trang, A4, không mã hóa; MD5 `0b9c26fed6e9cf20018e3ebf3dc0ff6b`.
- **Kết luận:** không cần đọc lại; bản đã đọc toàn văn ngày 12/11/2026 còn nguyên vẹn.

---

## Danh sách blocker (theo thứ tự ưu tiên)

| # | Blocker | Pha bị chặn | Cách gỡ |
|---|---------|-------------|---------|
| 1 | PersonalAI HEAD đã đổi (fb65119, 21/11) so với commit đã kiểm chứng (82bf3ac, 12/10) | P0 (spike) | P0 pin commit `82bf3ac` rõ ràng, hoặc kiểm chứng lại HEAD mới trước khi build |
| 2 | File compose 15 service / 100 GB RAM đặt trước, thiếu `.env`, 3 image cá nhân chưa kiểm chứng khả năng pull | P0 (spike) | P0 định nghĩa tập tối thiểu + viết `.env` mẫu; chỉ pull image khi đã chốt tập tối thiểu |
| 3 | DVC remote mặc định không có URL; remote SSH là IP nội bộ, không tới được | P1–P2 (dữ liệu) | Đã có phương án B: dùng CSV HuggingFace (A5 PASS) — không còn là blocker nếu chấp nhận tập con tự dựng |
| 4 | 5 lỗi repo TKG-Thinker (sai tên file, lệch đường dẫn, thiếu script e5, train lệch bài báo, test placeholder rỗng) | T0 | Sửa 5 lỗi ở T0 theo `evidence/06-tkg-bugs.md` (việc nhỏ, đã ghi rõ cách sửa từng lỗi) |
| 5 | MULTITQ chưa tải; giấy phép không khai báo | T0 | Tải 3 file JSON từ HF `chenziyang/MultiTQ` (~176 MB) ở T0; ghi rõ nguồn, không khẳng định giấy phép |
| 6 | veRL vendored "0.1", không pin version; README cài unpinned | Tier B | Pin bộ version đang chạy được ở T0 và ghi lại |
| 7 | Chưa biết cấu hình máy cá nhân | P0 (spike PersonalAI) | PENDING — hỏi sau theo 4 câu ở §C3; không chặn Tier A/B (chạy trên Kaggle/Colab) |
| 8 | Kaggle cần xác minh số điện thoại để mở GPU | Tier A/B | Triệu xác minh số điện thoại trên tài khoản Kaggle trước tuần 3 (việc 5 phút, làm một lần) |
| 9 | Giới hạn miễn phí: Kaggle ~30 GPU-giờ/tuần, phiên 12 giờ; Colab GPU không đảm bảo | Tier B, tuần 5 | Thiết kế Tier B vừa trong 12 giờ/phiên và trong ngân sách 30 giờ/tuần; chia nhỏ run, lưu checkpoint giữa chừng |

## Khuyến nghị nền tảng cho từng pha (chỉ dùng miễn phí)

| Pha | Nền tảng khuyến nghị | Vì sao |
|-----|----------------------|--------|
| P0 spike (stack PersonalAI) | **Máy cá nhân + Docker Desktop + Ollama** (PENDING xác nhận cấu hình) | Stack cần Docker và chạy lâu; Colab không có Docker, VM không có Docker/GPU. Nếu máy yếu (RAM < 16 GB hoặc không có GPU), phương án dự phòng: chạy Ollama bằng CPU + chỉ 2–3 service nhẹ (Qdrant + Neo4j + Ollama), hoặc thu nhỏ hơn nữa — quyết ở P0 khi đã biết cấu hình |
| P1 khói thử (20 tài liệu / 20 câu) | Máy cá nhân (cùng stack P0) | Cùng môi trường với P0, không tốn quota GPU cloud |
| P2–P3 (100 câu HotpotQA + ablation) | Máy cá nhân | Chạy lâu, nhiều lần gọi LLM; trên cloud miễn phí sẽ đốt hết quota tuần và hay bị ngắt giữa chừng |
| T0 (sửa lỗi repo, dựng index, retriever) | **Kaggle** (T4 x2) hoặc Colab (T4) | Cần GPU để encode corpus e5 + chạy retriever service; index build là việc một lần, vừa trong 1 phiên |
| Tier A (đánh giá 200 câu MULTITQ) | **Kaggle** (ưu tiên) | T4 x2, batch-commit mode, quota 30 giờ/tuần công khai; lưu kết quả ra output notebook trước khi hết phiên |
| Tier B (mini SFT+GRPO) | **Kaggle** (ưu tiên), Colab chỉ là dự phòng | Chỉ Kaggle mới có đủ VRAM (2×16 GB) + quota tuần + batch mode cho training; phải thiết kế run vừa trong 12 giờ/phiên, checkpoint sau mỗi bước, và tổng thời gian vừa trong 30 giờ/tuần (trải 2 tuần nếu cần) |
| Tuần 5 (KGC mini, DE-RotatE-sinc) | **Kaggle hoặc Colab** | Mô hình nhỏ, chạy CPU/GPU đều được; $0 cả hai nơi |

## Triệu cần làm gì (không gấp — làm trước tuần tương ứng)
- **Trước tuần 3 (TKG):** xác minh số điện thoại trên tài khoản Kaggle để mở GPU (5 phút, một lần). Kiểm tra `kaggle quota` còn đủ ~30 giờ cho tuần đó.
- **Khi được hỏi sau (không phải bây giờ):** trả lời 4 câu về máy cá nhân ở §C3 để chốt P0.
- **Không cần làm:** không cần đụng gì tới Modal (quyết định 22/11 20:22); không cần cài Docker trên VM này; không cần tải MULTITQ hay dữ liệu nào khác ngay bây giờ.

## Chỉ mục bằng chứng (evidence/)
| File | Nội dung |
|------|----------|
| `evidence/00-clone-personalai.log` | Clone PersonalAI: lệnh, HEAD fb65119 (21/11), mismatch với 82bf3ac |
| `evidence/01-clone-tkg.log` | Clone TKG-Thinker: lệnh, HEAD dde197c khớp kỳ vọng |
| `evidence/02-personalai-compose.md` | 15 service compose + image + tổng tài nguyên 184 GB limits / 100 GB reservations |
| `evidence/03-dvc-config.txt` | Nội dung `.dvc/config`, remote không URL, kết quả `nc` tới 10.16.88.76 |
| `evidence/04-hf-dataset-api.log` + `04-hf-tree-root.json` + `04-hf-tree-hotpotqa.json` | API HuggingFace HTTP 200, danh sách file + kích thước |
| `evidence/05-hotpotqa-csv.txt` | File CSV đã tải: kích thước, SHA-256, số dòng, vài dòng đầu |
| `evidence/06-tkg-bugs.md` | 5 lỗi TKG-Thinker với trích dẫn nguyên văn |
| `evidence/07-multitq-checks.log` + `07-multitq-github.json` + `07-multitq-hf.json` + `07-multitq-hf-tree.json` | MULTITQ GitHub + HF: HTTP 200, kích thước, giấy phép None |
| `evidence/08-vm-environment.log` | VM: không Docker/GPU/DVC, 4 CPU, 7,7 GB RAM, 140 GB trống; kích thước 2 repo |
| `evidence/09-free-platform-limits.md` | Giới hạn Colab/Kaggle/Ollama + nguồn + ngày kiểm tra |
| `evidence/10-thesis-pdf.txt` | Luận án PDF: kích thước, 153 trang, MD5 |
| `evidence/11-verl-version.txt` | veRL vendored "0.1", không pin, không requirements.txt/LICENSE |
| `hotpotqa_qa_pairs.csv` (thư mục prep) | File CSV HotpotQA đã tải (232.177 byte) |
