# PersonalAI 2.0 — kiểm chứng lại từ nguồn gốc, 12/11/2026

Nguồn: arXiv abstract + toàn văn HTML v5 (arXiv:2605.13481), repo GitHub Dzigen/PersonalAI (connector + trang repo), dataset HuggingFace dzigen/PAI-2_PreprocessedBenchmarks. Chỉ đọc, không chạy.

## 1. Thư mục

- Tiêu đề: "PersonalAI 2.0: Enhancing knowledge graph traversal/retrieval with planning mechanism for Personalized LLM Agents". 11 tác giả (Menschikov, Iskornev, Kharitonov, Bogdanova, Belkin, Lisitsyna, Sosedka, Dochkina, Kostoev, Perepechkin, Burnaev); Skoltech, SberAI, Huawei, Sber, MISIS, Sberbank, AIRI (Moscow). Liên hệ: m.menschikov@skoltech.ru.
- v1 13/05/2026, v5 sửa cuối 06/11/2026. Preprint, chưa qua phản biện, không venue. PAI-1 mới là bản đã đăng: IEEE Access 2026, vol. 14, tr. 58262–58281, doi 10.1109/ACCESS.2026.3682941 (ref [12]).
- Dị thường: header HTML v5 ghi doi 10.48550/arXiv.2506.17001 (ID khác) — lỗi template, đừng trích DOI này.
- Code: github.com/Dzigen/PersonalAI.

## 2. Bài toán và phương pháp (§III + App. A, v5)

- GraphRAG tra cứu tĩnh một lượt thiếu thông tin ở câu multi-hop. PAI-2: lập kế hoạch tìm kiếm rồi vừa tìm vừa sửa kế hoạch. Không huấn luyện: LLM frozen ở inference.
- Memorize pipeline: KHÔNG trình bày chi tiết trong bài này, dùng lại PAI-1. Trích triples → 3 loại đỉnh: object, thesis, episodic. Đồ thị heterogeneous + attributed, có hyperedge. Chống trùng lặp bằng exact string match → kiến thức diễn đạt khác nhau tạo subgraph rời nhau.
- QA pipeline: (0) Question Preprocessing: Q = Decompose(Enhance(Denoise(q))); (1) LLM sinh kế hoạch P^0, tối đa S_m = 8 bước; (2) trích entity, khớp tối đa V_m đỉnh object bằng dense embedding + BM25 (giá trị V_m KHÔNG tìm thấy trong văn bản v5); (3) sinh C_m clue-query (khảo sát 1–8); (4) duyệt đồ thị bằng KGraphTraverse — DÙNG LẠI thuật toán PAI-1 (BeamSearch, WaterCircles, NaiveRetriever), planning chỉ quyết định clue-query + đỉnh bắt đầu; tổ hợp BS+WC và BS+NR; lọc triple loại bỏ episodic, giữ top F_m (giá trị F_m KHÔNG tìm thấy); (5) tổng hợp kiến thức 2 tầng (clue-answer → kiến thức bước); (6) lặp + plan enhancement, quá bước tối đa → "No Answer"; (7) gộp đáp án sub-question.
- Siêu tham số duyệt (App. D): BeamSearch max_depth=3, max_paths=18, mean_alpha=0.75, threshold=0.5, fetch_n=50; WaterCircles hyper_num=15, episodic_num=15, chain_triplets_num=25, other_triplets_num=6; NaiveRetriever max_k=50. Cách hoạt động bên trong của BeamSearch/WaterCircles KHÔNG mô tả trong bài này — phải đọc PAI-1.
- Suy luận: num_predict=2048, seed=42, top_k=1, temperature=0.0; cache bật.

## 3. Kết quả (v5, Qwen2.5 7B + multilingual-e5-large)

- Metric: LLM-as-a-Judge, judge Qwen2.5 7B (cùng họ với generator — tự chấm), chấm 1/0. Kiểm chứng với người: 1.500 đáp án, 3 annotator, Krippendorff alpha 0,93, agreement 0,95, Pearson 0,88, kappa 0,88 (App. G). Judge khắt khe hơn người 0,02–0,03.
- Quy mô: RQ1: 1.000 cặp QA (NQ, HotpotQA, 2Wiki, MuSiQue), 500 (TriviaQA). RQ2–RQ5: 100 cặp đầu tiên mỗi benchmark. Bảng IV–VII là tập 100 câu, KHÔNG trộn với Bảng III.
- Bảng III (Best, RQ1): LightRAG bge-m3 mean 0,55; LightRAG m-e5-large 0,59; RAPTOR mpnet 0,46; RAPTOR m-e5-large 0,49; HippoRAG 2 contriever 0,63 (0,79/0,80/0,70/0,56/0,33); HippoRAG 2 m-e5-large 0,62; PAI-1 0,46; PAI-2 w/o preprocessing 0,64 (0,72/0,77/0,70/0,61/0,42); PAI-2 w/ preprocessing 0,62 (0,70/0,75/0,62/0,65/0,39).
- "+9pp" — SỬA CÁCH HIỂU: 9pp là trung bình của (0,65−0,56) 2Wiki và (0,42−0,33) MuSiQue vs HippoRAG 2 contriever, LẤY CẤU HÌNH TỐT NHẤT TỪNG BENCHMARK (2Wiki lấy hàng w/ preprocessing, MuSiQue lấy hàng w/o). Một cấu hình duy nhất (w/o): +5pp và +9pp, trung bình +7pp. Khác biệt có ý nghĩa thống kê (McNemar, p<0,05). PAI-2 THUA HippoRAG 2 trên NQ 7pp (0,72 vs 0,79, p<0,05), TriviaQA 3pp, HotpotQA 2pp (không có ý nghĩa TK). Hơn PAI-1 trung bình 18pp.
- Subset (Bảng II): NQ 2.000 QA/3.970 docs; TriviaQA 500/4.925; HotpotQA 2.000/3.933; 2Wiki 2.000/4.596; MuSiQue 1.931/4.185.
- Bảng VIII (precision/recall retrieval triple): PAI-2 recall 0,35 vs PAI-1 0,21 (+14pp), precision 0,13 vs 0,26 (giảm một nửa) — đánh đổi precision lấy recall.

## 4. Ablation và hạn chế

- RQ2 (Bảng IV, 100 câu): số bước tối đa 2→4→8→12→16: mean 0,63→0,66→0,67→0,67→0,67. Khuyến nghị tối đa 8 bước.
- RQ3 (Bảng V): clue-query 1→8: gain trung bình 3pp (0,64→0,67).
- RQ4 (Bảng VI, 100 câu): BS+NR bật 0,67 vs tắt 0,50; NR-only 0,66 vs 0,47; BS+WC 0,67 vs 0,48. Tắt plan enhancement giảm trung bình 18pp.
- RQ5 (Bảng VII, 100 câu): TẮT cả 3 thao tác preprocessing đạt mean cao nhất 0,66; bật cả 3 chỉ 0,59. Denoising đơn lẻ tốt nhất NQ (0,67); Decomposition đơn lẻ tốt nhất 2Wiki (0,71). Khuyến nghị: dùng chung thì không preprocessing hoặc chỉ denoising; multi-hop bật decomposition; tránh bật cả 3.
- MINE-1 (App. I): PAI-2 89% information-retention (chỉ đỉnh object+thesis, theo setup MINE), cao nhất Bảng XXI; Wikontic tốt nhất 86%, KGGen tốt nhất 73%. Caption Fig. 4 ghi Wikontic 28%/KGGen 39% là khi so cùng tầng model nhỏ — ĐỪNG trích "89% vs 28%". Nhận cả 3 loại đỉnh: Qwen2.5 7B đạt 96%; chỉ episodic 93%; 89% là số theo protocol hạn chế.
- Hạn chế tự nêu (§VIII): phụ thuộc LLM backbone; ontology đơn giản, đỉnh object thiếu định nghĩa form, thời gian chuyển thành text, exact match gây nhân bản triple; planning ít ích lợi ở single-hop, lỗi khớp entity lan truyền, trade-off recall–precision; chi phí: latency trung bình 136s/câu vs PAI-1 24s (5,7×), trung bình 42 LLM call/câu (vs 2), token prompt cao hơn 15,4× (§VIII) — nhưng App. J Bảng XXIX cho 15,7× với số khác (xem mâu thuẫn).
- Chi phí chi tiết (App. J): latency 85s (NQ)–200s (2Wiki), mean 136s; LLM call 28–57/câu, mean 42, tối đa 168; công thức số call: 2 + S*(5 + C*2); token prompt trung bình 37.833/câu (Bảng XXIX). Giảm S_m 8→4 giảm token ~2×.

## 5. Repo Dzigen/PersonalAI (12/11/2026)

- 1.580 commit, 2 sao, 0 fork, 0 open issue, tạo 27/07/2026, cập nhật cuối 12/10/2026 (HEAD 82bf3ac, chỉ sửa README; 5 commit gần nhất đều sửa README, không thay đổi code gần đây). Branch master. 1 release, 33 tag. License Apache-2.0.
- Release dùng trong bài: tag v2.3.7 (fe1e69b, 12/10) TỒN TẠI. BẪY: footnote §IV-C link tới github.com/Dzigen/Personal-AI/releases/tag/v2.3.7 (có gạch nối) — 404. Dùng tên repo không gạch nối. pyproject ở HEAD ghi version 2.2.1 (lạc hậu); URL Homepage/Issues/Documentation trỏ zer0o0ne/Personal-AI (tên cũ).
- README: About/Quick Start/Benchmarks/Documentation/Community đều TODO. Cấu trúc thư mục viết bằng tiếng Nga. Tự thừa nhận documentation/comments chưa đủ. Notebooks ví dụ ở docs/source/notebooks TỒN TẠI (init_personalai.ipynb + knowledge_graph, mem_pipeline, qa_pipeline).
- Root: configs/, data/ (chỉ .gitignore + qa_datasets/), debug/, deployment/, docs/, experiments/, notebooks/, scripts/deploy_kg_containers/, src/, tests/, .dvc/, pyproject.toml. KHÔNG có requirements.txt ở root (dependencies ở deployment/raw_requirements.txt), không setup.py, không thư mục models/, không docker-compose.yml ở root.
- deployment/docker-compose.yaml (360 dòng): 14 SERVICE: neo4j 5.21.0-enterprise (cần chấp nhận license), blazegraph, falkordb, opensearch 2.11.0, elasticsearch 8.11.1, weaviate, qdrant, mysql, postgresql, mongo 7.0.9, redis, workspace (image cá nhân m.menschikov/workspace:v13), empty_workspace (m.menschikov/empty_workspace:v1), ollama_agent (ollama 0.24.0). Milvus bị comment. Biến môi trường volume ngoài qua .env_base (kể cả lỗi chính tả NEO4J_EXTRNAL_VOLUME). Bài báo chỉ nói mỗi DB một container + Ollama, không nêu compose — thực tế repo nặng hơn nhiều so với "6 thành phần".
- DVC: có .dvc/; remote CHƯA kiểm chứng (không mở .dvc/config). Dữ liệu/dump dựng sẵn có lấy được qua DVC hay không: CHƯA RÕ.
- Dữ liệu: subset tiền xử lý tại HuggingFace dzigen/PAI-2_PreprocessedBenchmarks (App. C). Dataset viewer BỊ LỖI (DatasetGenerationCastError: CSV khác schema) — không load bằng datasets mặc định; đọc trực tiếp từng CSV (qa_pairs.csv, relevant_contexts.csv). Notebook tiền xử lý ở notebooks/download_datasets/. Nguồn: NQ train, TriviaQA rc.wikipedia/validation, HotpotQA distractor/validation, 2Wiki dev, MuSiQue validation; lọc độ dài 64–1024 ký tự, lấy các cặp đầu tiên.
- Bẫy setup: Quick Start TODO + tiếng Nga + ít comment; compose 14 service gồm Neo4j Enterprise + image cá nhân (chưa rõ pull public được không); tên repo cũ gây nhầm link; pyproject lạc hậu; HF viewer hỏng; DVC remote chưa rõ.

## 6. Phạm vi tái hiện (inference-only, không training)

- Driver GPU-giờ từ số liệu bài báo (1 máy TITAN RTX 24GB, 80 CPU, 504GB RAM): full 1 benchmark (~4.300 docs, ~1.000 câu): xây đồ thị 35–86 giờ (Bảng XII; trung bình ~47 giờ; 1,63–1,67 docs/phút) + QA ~38 giờ → ~73–124 giờ. Full 5 benchmark: xây 235 giờ + QA ~170 giờ → 400+ giờ, KHÔNG khả thi. Mini 50 docs + 20 câu: ~1–1,5 giờ. Smoke 20 docs + 5 câu: ~0,5 giờ.
- Khả thi: spike stack ngày đầu (bắt buộc); mini replication 50 docs/20 câu HotpotQA + judge local; ablation plan enhancement ON/OFF trên cùng 20 câu (hoặc S_m=2 vs 8); đọc hiểu + phân tích.
- Không nên nhận: tái hiện đầy đủ 5 benchmark; chạy baseline LightRAG/RAPTOR/HippoRAG 2; MINE-1 đầy đủ; claim "đạt 0,64 như bài báo" từ mini-run.
- Số dư Modal credit KHÔNG giả định — phải kiểm tra lại trước mọi lần chạy. Không có ước tính $ đã kiểm chứng trong nhiệm vụ này.

## 7. Không kiểm chứng được / mâu thuẫn

- Ngày v2–v4 không hiện trong bản fetch. Prompt judge (App. F, Bảng XIV): các ô hiển thị TRỐNG trong HTML v5 — đừng trích prompt judge; có thể bản PDF có (chưa mở PDF). V_m, F_m không tìm thấy trong văn bản v5 (có thể trong code/configs). BeamSearch/WaterCircles không mô tả trong bài (xem PAI-1). Tốc độ xây: 1,63 (§IV-C) vs 1,67 (Bảng XII) — trích phải ghi rõ nguồn. Token prompt: §VIII 39.180 vs 2.535 (15,4×) vs Bảng XXIX 37.833 vs 2.415 (15,7×) — dùng Bảng XXIX, ghi chú mâu thuẫn. DVC remote, khả năng pull image cá nhân: chưa kiểm chứng. Không có công thức reward/loss — đúng bản chất inference-only.
