# TKG-Thinker — kiểm chứng lại từ nguồn gốc, 12/11/2026

Nguồn: bản EMNLP trên ACL Anthology (PDF, tr. 3512–3533, đã đọc toàn bộ), trang arXiv abstract, repo carryTatum/TKG-Thinker qua GitHub connector (file thật, commit thật). Chỉ đọc, $0.

## 1. Thư mục

- Tiêu đề: "TKG-Thinker: Towards Dynamic Reasoning over Temporal Knowledge Graphs via Agentic Reinforcement Learning". Tác giả: Zihao Jiang*, Miao Peng*, Zhenyan Shan, Wenjie Xu, Ben Liu, Gong Chen, Ziqi Gao†, Min Peng† (Tsinghua Shenzhen, Wuhan University, HKUST Guangzhou).
- EMNLP 2026 main track, đã qua phản biện; Budapest, 24–29/10/2026. Anthology ID 2026.emnlp-main.152, DOI 10.18653/2026.emnlp-main.152. Tr. 3512–3533, 22 trang.
- arXiv:2602.05818, v1 05/02/2026, v2 07/02/2026. Nội dung trích trong báo cáo lấy từ bản ACL PDF; toàn văn PDF arXiv v2 KHÔNG đọc riêng.
- Code: github.com/carryTatum/TKG-Thinker (ghi trong Abstract bản ACL). Tài trợ: NSFC U23A20316 + Joint Laboratory on Credit Technology.

## 2. Bài toán

- TKGQA: trả lời câu hỏi nhạy thời gian bằng TKG. MULTITQ: quadruple (subject, relation, object, timestamp). CronQuestions: quintuple với khoảng thời gian (start–end).
- Ràng buộc: Equal, Before/After, First/Last, Multiple (Equal Multi, After First, Before Last). Độ hạt: năm/tháng/ngày. Đáp án: Entity hoặc Time.
- Vấn đề cũ (§1, Fig. 1): LLM ảo giác suy luận (phân rã sai, bỏ ràng buộc before/last); workflow tĩnh, retriever trả quadruple vi phạm ràng buộc thời gian mà model không tự sửa được.
- Câu hỏi nghiên cứu: có huấn luyện được LLM suy luận động + truy xuất trên TKGQA phức tạp bằng RL không?

## 3. Phương pháp (§4, Fig. 2)

- Hai giai đoạn: SFT cold-start (§4.1) → online RL với temporal tool calls (§4.2). Vòng think–action–observation kiểu ReAct. Ngân sách lượt tương tác Bmax = 8.
- 5 công cụ thời gian (§4.2.1): search_time(query); search_specific(query, t); search_before(query, t) (nghiêm ngặt trước t); search_after(query, t); search_between(query, t1, t2). Thêm think, plan, answer, observation. Prompt đầy đủ 9 hàm ở Phụ lục A.1, Fig. 5 — KHỚP TỪNG CHỮ với instruction.txt trong repo (đã đối chiếu).
- Quỹ đạo: Hn = (τ0, p, τ1, a1, o1, …, τn−1, an−1, on−1) (Eq. 2).
- SFT: teacher GPT-4o đóng vai agent, few-shot prompting (Phụ lục A.1). Lọc 2 tầng (rejection sampling): format validity + answer correctness. Dữ liệu sau lọc (Bảng 5, Phụ lục A.3): 10.271 quỹ đạo MULTITQ + 9.712 CronQuestions. Mục tiêu Eq. 1: LSFT = −Σ log πθ(yt | Q, y<t), chỉ loss trên token model sinh, loại observation. Siêu tham số (Bảng 6): LLaMA-Factory, full fine-tuning, 4 epochs, batch 4, grad accum 4, LR 1e-5, cosine, warmup 0.03, cutoff 8192, BF16.
- RL: khung RLVR, PPO hoặc GRPO qua veRL. Mục tiêu Eq. 9 (trích xuất PDF bị vỡ cột — chỉ mô tả thành phần theo §4.2.3, không chép nguyên dạng): clipping, importance ratio, advantage, phạt KL. PPO: G=1 + value function; GRPO: G>1 + advantage tương đối theo nhóm.
- Siêu tham số RL (Bảng 6 + Phụ lục A.5): 80 training steps, train batch 256, mini-batch 32, 5 rollouts, Bmax 8, temperature 0.7, top-15 evidence/query, max response 512 token/lượt, max observation 1024 token/lượt. Inference: temperature 0.01, top-p 0.95, max 512 token, tối đa 8 bước. Dữ liệu RL (không dùng trong SFT): 5.001 MULTITQ + 5.230 CronQuestions. Phần cứng gốc: 8× NVIDIA A800 80GB, PyTorch.
- Reward (§4.2.2, Eqs. 5–8, hệ số Bảng 6) — trích đúng định nghĩa: (1) Format: Rfmt = α·Ifmt, Ifmt ∈ {0,1}, α = 0.2. (2) Retrieval: Rret = γ·Iret, Iret ∈ {0,1} là CHỈ BÁO NHỊ PHÂN retriever có lấy được bằng chứng chứa đáp án đúng không, γ = 0.1 — SỬA cách diễn đạt cũ: KHÔNG phải tỉ lệ coverage liên tục. (3) Outcome: Rout = EM(apred, agold) ∈ {0,1}. (4) Tổng Eq. 8: Rall = Rout·(1 − (1−Ifmt)·λ) + (1−Rout)·(Rfmt + Rret) + (1−Rout)·δ·(1−Ifmt), λ = 0.4 (phạt đáp án đúng nhưng format sai), δ = 0.1 (fallback khi cả đáp án và format đều sai). Fig. 2: 3 rollout mẫu reward 1.0 / 0.7 / 0.1.

## 4. Kết quả — Bảng 1, §5.2 (Hits@1)

- Thiết lập (§5.1): retriever e5-base-v2, top-15 quadruple/query; backbone Qwen2.5-7B-Instruct, Llama3-8B-Instruct, Qwen3-4B-Instruct-2507. ♣ = SFT+GRPO, ♠ = SFT+PPO. BASELINE KHÔNG ĐƯỢC TÁC GIẢ CHẠY LẠI (Phụ lục A.4: lấy số đã báo cáo trong Qian et al. 2025, Chen et al. 2024b, QianyiHu et al. 2025).
- MULTITQ Overall / CronQuestions Overall: PoK 0.779/—; TempAgent 0.702/0.842; RTQA 0.765/—; TimeR4 0.728/—; ReAct RAG 0.398/0.809; ARI 0.380/0.707; CronKGQA 0.279/0.647; TKG-Thinker ♣ Qwen2.5-7B 0.855/0.893; ♣ Llama3-8B 0.810/0.915; ♣ Qwen3-4B 0.804/0.889; ♠ Qwen2.5-7B 0.824/0.868; ♠ Llama3-8B 0.799/0.873; ♠ Qwen3-4B 0.780/0.877.
- Cải thiện tuyệt đối vs baseline mạnh nhất: +7.60pp (MULTITQ), +7.30pp (CronQuestions) — số học khớp.
- Phân rã headline: Qwen GRPO MULTITQ: Single 0.910, Multiple 0.721, Entity 0.814, Time 0.955; CronQuestions: Simple 0.958, Complex 0.844, Entity 0.863, Time 0.949. Llama GRPO CronQuestions: Simple 0.968, Complex 0.875, Entity 0.893, Time 0.955; MULTITQ: Single 0.872, Multiple 0.659, Entity 0.756, Time 0.943.
- Câu phức tạp: +29.70pp ở MULTITQ (Multiple), +23.50pp ở CronQuestions (Complex) vs baseline tốt nhất. Điểm yếu tự thừa nhận: Single-type MULTITQ thua PoK (0.910 vs 0.929).
- Quy mô dữ liệu (Bảng 3–4, Phụ lục A.2): MULTITQ train 386.787 / valid 57.979 / test 54.584. CronQuestions train 350.000 / valid 30.000 / test 30.000.
- Cross-domain (Phụ lục B, Bảng 8–9, model huấn luyện trên MULTITQ đánh giá trên TimelineKGQA): Timeline-CronQuestion: RAG 0.235, LLaMA2-7B 0.169, GPT-4o 0.206, RTQA 0.298, Qwen2.5-7B 0.460, Llama3-8B 0.491. Timeline-ICEWS: RAG 0.265, LLaMA2-7B 0.111, GPT-4o 0.113, Qwen2.5-7B 0.508, Llama3-8B 0.462. Caption KHÔNG ghi lại metric trong đoạn đã đọc — KHÔNG khẳng định là Hits@1.

## 5. Ablation và hạn chế

- Bảng 2 (§5.3, MULTITQ, Hits@1): đầy đủ 0.855; w/o SFT 0.591 (−26.40; Multiple sụp đổ: After First 0.078, Before Last 0.084); w/o Plan 0.796 (−5.90); w/o Temporal Retrievers 0.458 (−39.70; định nghĩa: thay bằng purely semantic retriever bỏ qua ràng buộc thời gian; thiệt hại ở Entity 0.814→0.252, Time gần như không đổi 0.959).
- Bảng 10 (Phụ lục C, CronQuestions): đầy đủ 0.893; w/o SFT 0.638 (−25.50); w/o Plan 0.860 (−3.30); w/o Temporal Retrievers 0.821 (−7.2). KHÔNG đối xứng với MULTITQ — trích ablation phải kèm tên dataset.
- Backbone của Bảng 2/10: caption không ghi; số baseline trùng hàng Qwen SFT+GRPO nên nhiều khả năng là Qwen — SUY LUẬN, không khẳng định.
- Retriever (§5.4, Fig. 3): 4 retriever đều vượt baseline mạnh nhất; e5-base-v2/bge-m3 (contrastive) tốt hơn, rõ nhất ở Multiple; k=15 tối ưu. Số từng retriever KHÔNG trích được (trích xuất Fig. 3 bị vỡ).
- Động lực huấn luyện (§5.5, Fig. 4, Phụ lục D): PPO/GRPO reward tăng ổn định; số bước action/retrieval giảm rồi tăng; PPO reward ceiling cao hơn; entropy giảm; độ dài response hình chữ V. Trục x Fig. 4/6 dừng ở 60 step trong khi Bảng 6 ghi 80 — chỉ ghi nhận, không kết luận là lỗi.
- Hạn chế tác giả nêu: reward nặng chỉ báo nhị phân/rule-based, thiếu đánh giá quá trình suy luận trung gian (hướng tới: LLM Judge với rubric); dataset tương đối đơn giản, số hop hạn chế. Hạn chế do người đọc nhận thấy: baseline không chạy lại; repo thiếu nhiều thành phần.

## 6. Repo carryTatum/TKG-Thinker (12/11/2026)

- Public, main, HEAD dde197c, 6 commit, 4 sao, 0 fork, 0 release, 0 tag. Tạo 21/08/2026; commit cuối 08/09/2026 ("Update README.md"). 5/6 commit sau khởi tạo chỉ sửa README/citation — code không đổi từ 21/08/2026.
- Cấu trúc: .gitignore, README.md, image.png, instruction.txt; llm_agent/llm_agent/; retriever/ (index_builder.py, tkg_retriever_sever.py); scripts/ (build_index_bge.sh, retrieval_launch.sh, train_grpo_tkg.sh, test_grpo_multitq_qwen.sh); verl/ (veRL vendored, có main_ppo_tkg.py, fsdp_sft_trainer.py).
- CÓ: retriever FAISS + FastAPI, code RL/GRPO trên veRL chỉnh cho TKG, reward qa_em_format_tkg, prompt instruction.txt, 4 script shell.
- KHÔNG CÓ: data/; train/test parquet; corpus_full.jsonl; dữ liệu SFT; code sinh quỹ đạo SFT chuyên biệt + script chạy SFT (chỉ fsdp_sft_trainer.py generic); checkpoint; requirements.txt (README chỉ một dòng pip install không ghim version); thư mục model/; LICENSE; hướng dẫn tải dữ liệu.
- Lỗi a XÁC NHẬN: retrieval_launch.sh gọi retriever/tkg_retriever.py, file thật là tkg_retriever_sever.py ("sever" sai chính tả). File server thật: FastAPI cổng 8000, endpoint /health và /retrieve_time_batch, nhận đúng tham số script truyền — chỉ sai tên file.
- Lỗi b XÁC NHẬN, TỆ HƠN: build_index_bge.sh ghi index vào data/multitq/index_full/bge bằng bge-m3, đọc corpus data/multitq/corpus_full.jsonl. retrieval_launch.sh đọc index data/multitq/index_full/e5/e5_Flat.index bằng e5-base-v2, đọc corpus data/multitq/index_full/corpus_full.jsonl (khác cả vị trí corpus). MỚI: không có script build index cho e5 dù e5 là retriever chính của bài báo.
- Lỗi c XÁC NHẬN: train_grpo_tkg.sh BASE_MODEL='Qwen/Qwen2.5-7B' (base), bài báo dùng Instruct. MỚI: train đặt retriever.topk=10 (bài báo 15; script test đặt 15). Train/test hardcode n_gpus_per_node=8, total_training_steps=80, wandb, Ray; PROJECT_ROOT=/path/to/tkg-thinker là placeholder.
- Lỗi d XÁC NHẬN: README Step 4 trỏ sang OPPO-PersonalAI/Agent_Foundation_Models cho SFT trajectories. Repo ngoài KHÔNG mở trong nhiệm vụ này.
- Lỗi e MỚI: test_grpo_multitq_qwen.sh không chạy ngay được: BASE_MODEL="$PROJECT_ROOT/verl_checkpoints/" (trống), EXPERIMENT_NAME='' (rỗng) — template phải tự điền.
- Điểm cộng: RewardManager trong main_ppo_tkg.py có structure_format_score=0.2, final_format_score=0.1, retrieval_score=0.1 — trùng hệ số bài báo. NHƯNG repo tách format thành 2 hệ số trong khi Eq. (8) dùng một Rfmt + fallback δ; hàm compute_score_em CHƯA đọc — KHÔNG xác nhận code reward tương đương Eqs. (5)–(8).

## 7. Phạm vi trung thực

- Tầng A evaluation-only (làm trước): model base chưa huấn luyện (Qwen2.5-7B-Instruct hoặc Qwen3-4B-Instruct) + retriever repo + instruction.txt, 100–200 câu test MULTITQ phân tầng, Hits@1 bằng EM. Việc bắt buộc: tự lấy MULTITQ + dựng corpus_full.jsonl (nguồn/giấy phép chưa kiểm chứng); build FAISS index (sửa lỗi a+b); viết vòng lặp suy luận riêng (repo không có script eval đơn giản; script test là veRL val_only đòi 8 GPU + Ray; harness tự viết phải ghi rõ). Chỉ tuyên bố "đánh giá model base... Hits@1 = X", không tuyên bố tái hiện 0.855.
- Tầng B mini SFT+GRPO (sau Tầng A, rủi ro cao): quỹ đạo teacher ít → lọc → SFT mini → GRPO mini 1 GPU. Chênh lệch bắt buộc phải liệt kê: teacher GPT-4o tốn phí API (teacher local = đổi phương pháp); tự viết code sinh quỹ đạo; SFT gốc full-FT 4 epoch; RL gốc 8×A800 batch 256, 80 step, 5 rollout; veRL vendored + Ray + vLLM không ghim version → dependency hell. Không đưa ước tính $ (không nguồn giá nào kiểm chứng trong nhiệm vụ đọc; mọi số $ trước đây là ước tính chưa kiểm chứng, không dùng làm căn cứ ngân sách).
- Tầng C tái hiện đầy đủ: KHÔNG khả thi với 1 GPU (8×A800 + 10.271+9.712 quỹ đạo GPT-4o + RL 5.001+5.230 cặp + data/checkpoint/code SFT repo không phát hành).
- Thứ tự học: bài báo + Phụ lục A → KG/quadruple + embedding/FAISS + retriever thời gian → ReAct/tool-use → Hits@1/EM (Tầng A) → SFT/PPO/GRPO/veRL (Tầng B). Just-in-time.
- Không kiểm chứng: PDF arXiv v2 toàn văn; repo OPPO ngoài; hàm compute_score_em; cây file đầy đủ dưới verl/; nguồn tải/giấy phép/định dạng corpus_full.jsonl; checkpoint ở nơi khác (HF...); số Fig. 3; dạng chính xác Eq. (9); metric Bảng 8–9; mọi ước tính $ và số dư Modal credit.
