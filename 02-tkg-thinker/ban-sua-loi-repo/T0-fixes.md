# T0 — Bản nháp sửa 5 lỗi repo TKG-Thinker (DRAFT, chưa chạy)

Ngày viết: 22/11/2026 (chuẩn bị trước cho Tuần 3, 12–18/12/2026). Trạng thái: **bản nháp,
chưa từng chạy** — T0 phải kiểm chứng từng script trên nền tảng đã chốt (Kaggle ưu tiên)
trước khi dùng cho Tier A/B.

- Repo gốc: `tkg-repo/` (HEAD `dde197c`, 08/09/2026 — khớp đúng commit đã kiểm chứng 12/11).
- Quy tắc: **không sửa gì trong `tkg-repo/`**. Mọi file đã sửa nằm trong thư mục này
  (`week1-prep/tkg-fixes/`); ở T0, copy chúng vào `tkg-repo/scripts/` (ghi đè 3 file cũ,
  thêm 1 file mới) sau khi đã sao lưu bản gốc.
- Nguồn kiểm chứng: `prep-2026-11-22/evidence/06-tkg-bugs.md` (trích nguyên văn từng file).
  Số dòng dưới đây là số dòng trong file gốc ở HEAD `dde197c`.

## Bug 1 — Launch script gọi file không tồn tại

| | |
|---|---|
| File gốc | `tkg-repo/scripts/retrieval_launch.sh`, dòng 17 |
| Nguyên văn | `python "$PROJECT_ROOT/retriever/tkg_retriever.py" \` |
| Lỗi | `retriever/` chỉ có `index_builder.py` và `tkg_retriever_sever.py` (chữ "sever" — lỗi chính tả của "server"). Không tồn tại file `tkg_retriever.py`. Chạy script gốc sẽ lỗi ngay `No such file`. |
| Sửa | Đổi thành `python "$PROJECT_ROOT/retriever/tkg_retriever_sever.py" \` |
| File đã sửa | `tkg-fixes/retrieval_launch.sh` |
| Kiểm chứng ở T0 | `ls retriever/` thấy `tkg_retriever_sever.py`; chạy launch script, kiểm tra service trả về HTTP 200 ở cổng 8000. Các tham số còn lại (`--index_path`, `--corpus_path`, `--topk`, `--retriever_model`, `--faiss_gpu`) đã khớp argparse của `tkg_retriever_sever.py` (dòng 527–532 file đó) nên giữ nguyên. |

## Bug 2 — Lệch đường dẫn index/corpus giữa script build và script launch (bge vs e5)

| | |
|---|---|
| File gốc | `tkg-repo/scripts/build_index_bge.sh` dòng 5–6 + `tkg-repo/scripts/retrieval_launch.sh` dòng 5–7 |
| Nguyên văn | Build: `corpus_file=$PROJECT_ROOT/data/multitq/corpus_full.jsonl`, `save_dir=$PROJECT_ROOT/data/multitq/index_full/bge`. Launch: `INDEX_DIR=$PROJECT_ROOT/data/multitq/index_full/e5`, `index_file=$INDEX_DIR/e5_Flat.index`, `corpus_file=$PROJECT_ROOT/data/multitq/index_full/corpus_full.jsonl`. |
| Lỗi | Hai script không khớp nhau ở cả thư mục index (bge vs e5) lẫn đường dẫn corpus (`data/multitq/corpus_full.jsonl` vs `data/multitq/index_full/corpus_full.jsonl`). Index build ra sẽ không bao giờ được launch script đọc. |
| Sửa | (1) File build mới `tkg-fixes/build_index_e5.sh` ghi index vào `data/multitq/index_full/e5` (khớp launch script). (2) Cuối script build mới, copy corpus sang `data/multitq/index_full/corpus_full.jsonl` (khớp đường dẫn launch script đọc). Hai bên gặp nhau ở cùng một cặp đường dẫn. |
| File đã sửa | `tkg-fixes/build_index_e5.sh` (mới), `tkg-fixes/retrieval_launch.sh` (giữ nguyên đường dẫn) |
| Kiểm chứng ở T0 | Sau khi chạy build: `ls data/multitq/index_full/e5/e5_Flat.index` và `ls data/multitq/index_full/corpus_full.jsonl` đều tồn tại; launch script chạy và trả kết quả truy hồi. |

## Bug 3 — Không có script build index cho e5

| | |
|---|---|
| File gốc | `tkg-repo/scripts/` chỉ có đúng 4 file: `build_index_bge.sh`, `retrieval_launch.sh`, `test_grpo_multitq_qwen.sh`, `train_grpo_tkg.sh` |
| Lỗi | Không có cách nào build index e5 bằng script có sẵn, trong khi launch script đọc index e5. |
| Sửa | Viết file mới `tkg-fixes/build_index_e5.sh`, chép từ `build_index_bge.sh` và đổi: `retriever_name` bge → e5, model `$PROJECT_ROOT/model/bge-m3` → `$PROJECT_ROOT/model/e5-base-v2`, `save_dir` `.../index_full/bge` → `.../index_full/e5`, `--pooling_method mean` được GIỮ NGUYÊN (script BGE gốc đã truyền `mean`; giá trị này đúng cho e5 theo bảng `MODEL2POOLING` trong `retriever/index_builder.py` có `"e5": "mean"`, và retriever lúc chạy cũng hardcode pooling `"mean"` — hai bên khớp), `CUDA_VISIBLE_DEVICES` 0–7 → 0,1 (Kaggle T4 x2). Giữ nguyên: `--faiss_type Flat` (tên file sinh ra là `e5_Flat.index`, khớp launch script), `--max_length 256`, `--batch_size 512`, `--use_fp16`, `--save_embedding`. |
| File đã sửa | `tkg-fixes/build_index_e5.sh` (mới) |
| Kiểm chứng ở T0 | Chạy trên tập con nhỏ trước (cắt corpus 1.000 dòng) để chắc script chạy được, rồi mới chạy full corpus. Lưu ý: `index_builder.py` đặt `HF_HUB_OFFLINE=1` và load model `local_files_only=True` — model e5 phải tải sẵn vào `$PROJECT_ROOT/model/e5-base-v2` trước (xem § "Việc còn lại ở T0"). |

## Bug 4 — Train script lệch bài báo

| | |
|---|---|
| File gốc | `tkg-repo/scripts/train_grpo_tkg.sh` |
| Nguyên văn | Dòng 25: `export BASE_MODEL='Qwen/Qwen2.5-7B'` (bản base). Dòng 83: `retriever.topk=10`. Dòng 67: `trainer.logger=['wandb']`. Dòng 71: `trainer.n_gpus_per_node=8`. |
| Lỗi / lệch | (a) Bài báo huấn luyện **Qwen2.5-7B-Instruct**, không phải bản base. (b) Bài báo dùng `retriever.topk=15`. (c) `wandb` cần tài khoản + mạng W&B — không phù hợp nền tảng miễn phí. (d) 8 GPU không có ở gói miễn phí. |
| Sửa | `tkg-fixes/train_grpo_tkg.sh`: `BASE_MODEL='Qwen/Qwen2.5-7B-Instruct'`; `retriever.topk=15`; `trainer.logger=['console']`; `trainer.n_gpus_per_node=1` + `export CUDA_VISIBLE_DEVICES=0`; `EXPERIMENT_NAME='tkg-grpo-qwen2.5-7b-instruct'` (đổi tên theo model mới). Giảm batch size cho 1 GPU 16GB (xem bảng dưới). |
| File đã sửa | `tkg-fixes/train_grpo_tkg.sh` |
| Kiểm chứng ở T0 | Chạy thử với `total_training_steps` nhỏ (đổi tạm thành 1–2 step) để chắc script khởi động được, rồi mới chạy đủ 80 step. |

### Các giá trị batch size đã đổi cho 1 GPU (lệch CÓ CHỦ Ý cho gói miễn phí)

| Tham số | Gốc (dòng) | Bản sửa | Ghi chú |
|---|---|---|---|
| `data.train_batch_size` | 256 (dòng 35) | 32 | Giảm 8 lần cho vừa VRAM 16GB |
| `data.val_batch_size` | 1024 (dòng 36) | 128 | Như trên |
| `ppo_mini_batch_size` | 256 (dòng 49) | 32 | Như trên |
| `ppo_micro_batch_size` | 64 (dòng 50) | 4 | Như trên |
| `rollout.log_prob_micro_batch_size` | 128 (dòng 54) | 8 | Như trên |
| `ref.log_prob_micro_batch_size` | 128 (dòng 58) | 8 | Như trên |
| `tensor_model_parallel_size` | 2 (dòng 55) | 1 | 1 GPU thì không chia tensor parallel |
| `trainer.n_gpus_per_node` | 8 (dòng 71) | 1 | Kaggle T4 x2 có 2 GPU; bản nháp dùng 1 GPU theo yêu cầu nhiệm vụ. Nếu OOM thì thử 2 GPU (n_gpus_per_node=2, CUDA_VISIBLE_DEVICES=0,1) |

**Kiểm chứng logger `console`:** `trainer.logger=['console']` là giá trị hợp lệ của veRL
vendored trong repo — `tkg-repo/verl/trainer/config/ppo_trainer.yaml` dòng 170:
`logger: [ 'console', 'wandb' ]`. Đổi sang console chỉ bỏ ghi log lên W&B, không đổi
hành vi huấn luyện.

**GIỮ NGUYÊN theo bài báo / file gốc (không đổi):** lr 1e-6, lr_warmup_steps_ratio 0.285,
kl_loss_coef 0.001 (low_var_kl), temperature 0.7, n_agent 5, n=1, max_turns 8,
total_training_steps 80, total_epochs 5, hệ số reward 0.2 / 0.1 / 0.1 (khớp bài báo),
max_prompt_length 13824, max_response_length 512, max_start_length 2048,
max_obs_length 1024, gpu_memory_utilization 0.6, gradient/param/optimizer offload bật.

**Cảnh báo:** GRPO full-parameter 7B trên 1 GPU T4 16GB có nguy cơ OOM cao dù đã offload.
Nếu OOM ở T0: thử cấu hình 2 GPU Kaggle trước; nếu vẫn OOM thì bỏ GRPO, chỉ làm
SFT-LoRA theo kế hoạch Tier B đã chốt (không cố ép chạy).

## Bug 5 — Test script có placeholder rỗng

| | |
|---|---|
| File gốc | `tkg-repo/scripts/test_grpo_multitq_qwen.sh` |
| Nguyên văn | Dòng 25: `export BASE_MODEL="$PROJECT_ROOT/verl_checkpoints/"` (một thư mục, không phải checkpoint). Dòng 26: `export EXPERIMENT_NAME=''` (rỗng; file log sẽ thành `.log`). |
| Lỗi | Chạy script gốc sẽ trỏ model tới một thư mục (lỗi load checkpoint) và ghi log ra file tên `.log`. |
| Sửa | `tkg-fixes/test_grpo_multitq_qwen.sh`: `BASE_MODEL="$PROJECT_ROOT/verl_checkpoints/tkg-grpo-qwen2.5-7b-instruct"` (khớp `trainer.default_local_dir` của train script đã sửa); `EXPERIMENT_NAME='tkg-grpo-qwen2.5-7b-instruct-eval'` (tên riêng cho lần đánh giá, không ghi đè log/checkpoint của lần train). Cả hai giá trị đều ghi rõ **ĐIỀN LẠI Ở T0** nếu checkpoint thực tế nằm chỗ khác. Đồng thời chuyển sang 1 GPU + logger console + batch size nhỏ như train script. |
| File đã sửa | `tkg-fixes/test_grpo_multitq_qwen.sh` |
| Kiểm chứng ở T0 | Sau Tier B, `ls` đường dẫn checkpoint trước khi chạy test; chạy test và kiểm tra file log có tên đúng, không phải `.log`. |

**GIỮ NGUYÊN theo file gốc (đúng cho eval):** `retriever.topk=15` (dòng 83 gốc),
reward 0/0/0 (dòng 84–86 gốc), temperature 0.01, `+trainer.val_only=true`.

**Điểm đáng ngờ GIỮ NGUYÊN nhưng cần kiểm chứng:** file gốc đặt
`trainer.total_training_steps=400` trong một lần chạy `val_only=true` (dòng 78 gốc).
Giá trị này được giữ nguyên trong bản sửa nhưng rất có thể không có tác dụng ở chế độ
val-only — T0 kiểm chứng khi chạy thử (nếu veRL báo lỗi hoặc bỏ qua thì ghi lại).

## Những gì KHÔNG đổi (đã kiểm chứng là đúng, giữ nguyên)

- Hệ số reward 0.2 / 0.1 / 0.1 trong train script (khớp bài báo Eqs. 5–8, Bảng 6).
- `retriever.url="http://127.0.0.1:8000"` trong cả train và test (khớp cổng uvicorn 8000
  của `tkg_retriever_sever.py`).
- `data.train_files` / `data.val_files` trỏ tới `train.parquet` / `test.parquet` trong
  `data/multitq/` (tên file giữ nguyên; T0 phải tự chuyển từ JSON đã tải).
- Cấu trúc `ray stop` / `RAY_SESSION_DIR` / `ulimit -n 65535` ở đầu train/test script.

## Việc còn lại ở T0 (chưa làm trong đợt chuẩn bị này)

1. **Tải model e5** vào `$PROJECT_ROOT/model/e5-base-v2` (bắt buộc trước khi build index;
   `index_builder.py` chạy offline hoàn toàn). TODO: xác nhận HF repo id của model
   e5-base-v2 — trong repo TKG-Thinker không ghi id này ở đâu (README và
   `instruction.txt` đều không nhắc); id thường gặp là `intfloat/e5-base-v2` nhưng
   **chưa kiểm chứng**, T0 xác nhận rồi mới tải.
2. **Dựng `data/multitq/corpus_full.jsonl`** từ 3 file JSON đã tải về
   `prep-2026-11-22/multitq/` (train/dev/test.json). Repo không kèm script dựng corpus;
   T0 tự viết (mỗi dòng 1 quadruple dạng `{"contents": ...}` theo định dạng
   `index_builder.py` đọc — kiểm tra `load_corpus` dùng `datasets.load_dataset('json')`
   và trường `contents`).
3. **Chuyển JSON → parquet** cho train/test (`train.parquet`, `test.parquet`) theo đúng
   schema veRL cần (xem `verl/trainer/main_ppo_tkg.py` + dữ liệu mẫu nếu có).
4. **Điền `PROJECT_ROOT`** (`/path/to/tkg-thinker`) trong cả 4 script thành đường dẫn thật
   trên Kaggle/Colab.
5. **Điền lại `BASE_MODEL`** trong test script nếu checkpoint Tier B nằm chỗ khác.
6. **Pin version môi trường** ở T0 (torch/transformers/datasets/faiss-gpu/vLLM/ray... —
   repo không pin gì; ghi lại bộ version chạy được, xem Phase 0 §B4).
7. **Sao lưu 3 script gốc** trước khi ghi đè bằng bản sửa (giữ lại để đối chiếu).
8. **Kiểm chứng `total_training_steps=400`** trong test script (val_only) như đã nêu trên.

## Sửa 25/11/2026 (v1.5 — sau Version #5 Kaggle OOM)

- Bỏ `--faiss_gpu` khỏi retrieval_launch.sh: index FAISS chạy CPU. Lý do:
  Version #5 lỗi CUDA out-of-memory ở cell harness (GPU 1 chỉ còn 42,81 MiB
  trống) vì Qwen 8-bit bị load 2 lần (kernel + harness) cộng server giữ ~2,4
  GB trên GPU. Model e5 vẫn trên GPU (server hardcode `.cuda()`) — chỉ index
  chuyển CPU. Đồng bộ: bản nhúng trong 2 notebook (Kaggle + Colab) == file
  này; notebook còn giải phóng Qwen sau smoke test và cell harness báo lỗi
  thật.

## Sửa 25/11/2026 (v1.6 — sau Version #6 Kaggle OOM ở câu 30)

- Qwen 4-bit NF4 thay 8-bit (cả smoke test + harness) + expandable_segments +
  in tiến độ từng câu. Server KHÔNG sửa lần này (e5 vẫn trên GPU, FAISS trên
  CPU): 4-bit đã giải phóng ~3,6 GB, đủ headroom ngay cả khi tiến trình lạ
  4,62 GB vẫn còn. Sửa server (chuyển e5 sang CPU) là phương án dự phòng nếu
  Version #7 vẫn OOM.
- Kết quả từng phần Version #6: 29/200 câu, 23 answered / 5 no_answer /
  1 retriever_error, 4 hits → Hits@1 từng phần 4/29 ≈ 13,8% (n=29, chưa phải
  số Tier A cuối cùng).
