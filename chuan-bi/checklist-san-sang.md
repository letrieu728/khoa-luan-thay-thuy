# Checklist sẵn sàng cuối cùng — kế hoạch 3 tài liệu

Trạng thái 19/12/2026: checklist chuẩn bị giai đoạn 0, trạng thái hiện hành ở README gốc.

Ngày làm: 22/11/2026 tối (+07). Mọi mục "SẴN SÀNG" nghĩa là đã chuẩn bị xong
trên VM này và đã kiểm chứng (xem `week1-prep/evidence/final-verification-2026-11-22.md`).
Mọi mục "CHỜ" đều ghi rõ chờ cái gì — không còn việc chuẩn bị nào làm được
trên VM này mà không cần máy cá nhân / GPU miễn phí / tới ngày bắt đầu.

## P0 — Spike stack PersonalAI (28/11–4/12, tuần 1)

| # | Việc | Trạng thái | File / bằng chứng |
|---|---|---|---|
| P0-1 | Stack tối thiểu 6 service (draft) | SẴN SÀNG (draft, chưa chạy) | `week1-prep/personalai-minimal-stack/docker-compose.minimal.yml` + `.env.example` + `P0-minimal-stack.md` |
| P0-2 | Pin commit `82bf3ac` (còn tồn tại, đã kiểm chứng qua API) | SẴN SÀNG (quyết định) | `week1-prep/evidence/verification-2026-11-22.md` §4 |
| P0-3 | Checkout commit + diff 3 file compose/params vs `fb65119` | CHỜ — máy cá nhân (cần Docker + repo) | Làm ở P0 trên máy Triệu |
| P0-4 | `docker compose up -d` + kiểm tra từng service | CHỜ — máy cá nhân | Checklist §8 trong `P0-minimal-stack.md` |
| P0-5 | `ollama pull qwen2.5:7b` (4,7 GB) | CHỜ — máy cá nhân | Làm ở P0 |
| P0-6 | Ghi digest image thực tế sau lần pull đầu | CHỜ — máy cá nhân | Làm ở P0 |
| P0-7 | Cấu hình máy cá nhân (RAM/GPU/OS/Docker Desktop?) | CHỜ — hỏi Triệu sau (đã hoãn theo quyết 22/11 20:25) | 4 câu hỏi trong `phase0-readiness.md` §C3 |

## P1 — Khói thử PersonalAI: 20 tài liệu / 20 câu (28/11–4/12, tuần 1)

| # | Việc | Trạng thái | File / bằng chứng |
|---|---|---|---|
| P1-1 | Dữ liệu: 20 câu HotpotQA đầu + context tương ứng | SẴN SÀNG | `hotpotqa_qa_pairs.csv` + `hotpotqa-full/relevant_contexts.csv`; cách lấy xem `week1-prep/p2-data-note.md` |
| P1-2 | Chạy pipeline Memorize + QA trên stack P0, đo tốc độ build + độ trễ | CHỜ — máy cá nhân (cần stack P0 chạy được) | Làm ở P1 |
| P1-3 | Gate G1 (tối đa 2 ngày, nếu không xong thì Plan B) | CHỜ — tới ngày bắt đầu P1 | Theo lịch tuần tự |

## P2 — 100 câu HotpotQA, cấu hình chuẩn bài báo (5–11/12, tuần 2)

| # | Việc | Trạng thái | File / bằng chứng |
|---|---|---|---|
| P2-1 | 100 câu đầu + 200 context cần nạp | SẴN SÀNG | `week1-prep/p2-data-note.md`; hash `week1-prep/evidence/hotpotqa-full-hashes.txt` |
| P2-2 | Chạy 100 câu (BS+NR, plan enhancement ON, không tiền xử lý câu hỏi) | CHỜ — máy cá nhân | Làm ở P2 |
| P2-3 | Ghi tốc độ build + độ trễ/câu để đối chiếu bài báo | CHỜ — máy cá nhân | Làm ở P2 |

## P3 — Ablation PersonalAI (5–11/12, tuần 2)

| # | Việc | Trạng thái | File / bằng chứng |
|---|---|---|---|
| P3-1 | Thiết kế ablation (theo Tables IV–VII bài báo) | SẴN SÀNG (trong tài liệu tóm tắt + kế hoạch) | `files/tom-tat-va-ke-hoach-3-tai-lieu/tom-tat-va-ke-hoach-3-tai-lieu.docx` |
| P3-2 | Chạy ablation trên máy cá nhân | CHỜ — máy cá nhân | Làm ở P3 |
| P3-3 | Báo cáo giữa kỳ (Gate G2 — Triệu duyệt trước khi gửi thầy) | CHỜ — tới 11/12, Triệu duyệt | Không gửi tự động |

## T0 — Sửa lỗi repo + dựng index/retriever TKG-Thinker (12–18/12, tuần 3)

| # | Việc | Trạng thái | File / bằng chứng |
|---|---|---|---|
| T0-1 | 4 script đã sửa (draft) | SẴN SÀNG (draft, chưa chạy) | `week1-prep/tkg-fixes/` (retrieval_launch.sh, build_index_e5.sh, train_grpo_tkg.sh, test_grpo_multitq_qwen.sh) + `T0-fixes.md` |
| T0-2 | Corpus `corpus_full.jsonl` (461.329 dòng, đã kiểm chứng) | SẴN SÀNG | `t0-data/corpus_full.jsonl` (+ `.stats.json`); bằng chứng `t0-data/evidence/` |
| T0-3 | Model e5-base-v2 (9 file, ~439 MB, đã kiểm chứng hash) | SẴN SÀNG | `t0-data/e5-base-v2/`; hash `t0-data/evidence/e5-hashes.txt` |
| T0-4 | Dữ liệu MULTITQ 3 file JSON (499.350 câu — đính chính: test 54.584, không phải 54.484) | SẴN SÀNG | `multitq/`; hash `week1-prep/evidence/multitq-hashes.txt` |
| T0-5 | Harness Tier A (draft, chưa chạy) | SẴN SÀNG (draft) | `t0-data/tier-a-eval-harness-DRAFT.py` (8 giả định A1–A8 cần kiểm chứng) |
| T0-6 | Copy corpus + model e5 + 4 script lên máy chạy T0; điền PROJECT_ROOT | CHỜ — GPU miễn phí (Kaggle ưu tiên) | Làm ở T0 |
| T0-7 | Build index e5 (thử 1.000 dòng trước, rồi full) | CHỜ — GPU miễn phí | Làm ở T0 |
| T0-8 | Chuyển train/test JSON → parquet cho veRL | CHỜ — GPU miễn phí (đọc schema `main_ppo_tkg.py` ở T0) | Làm ở T0 |
| T0-9 | Pin version môi trường; kiểm chứng `total_training_steps=400` (val_only) | CHỜ — GPU miễn phí | Làm ở T0 |
| T0-10 | Kiểm chứng 8 giả định harness (A1–A8) với `llm_agent/generation_tkg.py` | CHỜ — GPU miễn phí | Làm ở T0 |
| T0-11 | Xác minh số điện thoại Kaggle để mở GPU | CHỜ — Triệu làm (5 phút, một lần, trước tuần 3) | Triệu tự làm trên tài khoản Kaggle |

## Tier A — Đánh giá mô hình nền Qwen2.5-7B-Instruct, 200 câu MULTITQ (12–18/12, tuần 3)

| # | Việc | Trạng thái | File / bằng chứng |
|---|---|---|---|
| A-1 | Harness draft + mẫu 200 câu phân tầng theo qtype | SẴN SÀNG (draft) | `t0-data/tier-a-eval-harness-DRAFT.py` |
| A-2 | Chạy harness trên Kaggle/Colab, lưu results/traces/summary | CHỜ — GPU miễn phí + T0 xong | Làm ở Tier A |
| A-3 | Ghi rõ: đây là evaluation-only, KHÔNG phải "tái hiện TKG-Thinker" | Quy tắc ghi chép (áp dụng khi báo cáo) | Xem header harness |

## Tier B — Mini SFT+GRPO (19–25/12, tuần 4)

| # | Việc | Trạng thái | File / bằng chứng |
|---|---|---|---|
| B-1 | Script train/test đã sửa (draft) | SẴN SÀNG (draft) | `week1-prep/tkg-fixes/train_grpo_tkg.sh`, `test_grpo_multitq_qwen.sh` |
| B-2 | Quyết định Tier B (Gate G3 — quota Kaggle) | CHỜ — sau Tier A | Theo lịch tuần tự |
| B-3 | Chạy mini SFT+GRPO, ghi mọi độ lệch so với bài báo | CHỜ — GPU miễn phí + Gate G3 | Làm ở Tier B |
| B-4 | Báo cáo cuối kỳ (Gate G2 — Triệu duyệt trước khi gửi thầy) | CHỜ — tới 25/12, Triệu duyệt | Không gửi tự động |

## Tuần 5 — Mini KGC DE-RotatE-sinc, tùy chọn (26/12–1/1)

| # | Việc | Trạng thái | File / bằng chứng |
|---|---|---|---|
| W5-1 | Thiết kế mini KGC (tập con ICEWS14) | SẴN SÀNG (trong tài liệu tóm tắt + kế hoạch) | `files/tom-tat-va-ke-hoach-3-tai-lieu/tom-tat-va-ke-hoach-3-tai-lieu.docx` |
| W5-2 | Chạy trên Kaggle/Colab miễn phí | CHỜ — GPU/CPU miễn phí + tới ngày bắt đầu | Làm ở tuần 5 nếu Triệu chốt làm |
| W5-3 | Số liệu luận án chỉ dùng sau khi hỏi tác giả (Gate G4) | CHỜ — hỏi tác giả trước khi trích | Không trích số MR/MRR Ch.2 khi chưa hỏi |

## Việc của Triệu (không gấp)

| Việc | Hạn |
|---|---|
| Xác minh số điện thoại Kaggle để mở GPU (5 phút, một lần) | Trước tuần 3 (12/12) |
| Trả lời 4 câu về máy cá nhân khi được hỏi (RAM/GPU/OS/Docker Desktop?) | Khi P0 bắt đầu (28/11) — không hỏi trước |
| Duyệt báo cáo giữa kỳ trước khi gửi thầy (Gate G2) | 11/12 |
| Duyệt báo cáo cuối kỳ trước khi gửi thầy (Gate G2) | 25/12 |
