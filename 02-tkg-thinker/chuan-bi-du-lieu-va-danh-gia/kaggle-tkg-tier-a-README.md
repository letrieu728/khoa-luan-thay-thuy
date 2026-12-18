# Notebook Kaggle — TKG-Thinker Tier A (đánh giá mô hình nền)

> **TRẠNG THÁI: NOTEBOOK ĐÃ BUILD XONG — 23/11/2026 ~10:08 +07.**
>
> File notebook kèm theo (`kaggle-tkg-tier-a.ipynb`, 31 cell, 109.432 byte) đã được
> build xong theo đúng kế hoạch chuyển đổi 19 bước ở cuối file này, kèm kiểm chứng
> tĩnh đầy đủ (xem mục "Báo cáo build notebook (23/11/2026)" ngay dưới đây).
>
> **Phê duyệt:** Triệu đã đồng ý bằng lời rõ ràng lúc **10:02 ngày 23/11/2026**
> ("Đồng ý, build notebook Kaggle", chọn trên nút xác nhận) — thỏa mãn yêu cầu
> mà hệ thống đặt ra khi gắn cờ execution-risk cho nội dung notebook Colab
> (chứa code) ở phiên trước.
>
> **Bối cảnh mới:** lần thử lại Colab lúc 8:40 sáng 23/11 cũng thất bại ở cùng
> bước IdP (xác nhận 10:04) — tổng cộng 3 lần thử đều chặn ở `idp.vnu.edu.vn`,
> không đặt thêm lịch thử lại. Bản Kaggle này từ phương án dự phòng thành
> **hướng chạy chính** cho Tier A.

## Version #1 THẤT BẠI — 23/11/2026 ~11:20 +07, đã sửa thành v1.2

- Commit Version #1 (GPU T4 x2, bắt đầu 10:51) lỗi sau **27,6 giây**, ngay cell
  đầu tiên (kg-03, kiểm tra môi trường): `FileNotFoundError: [Errno 2] No such
  file or directory: '/kaggle/tmp'` — `shutil.disk_usage("/kaggle/tmp")` trong
  khi thư mục này **không tồn tại sẵn trong môi trường chạy Commit** của Kaggle.
  Chưa tới bước thí nghiệm, không có kết quả nào (Output 0 B, không có
  `tier-a-results.tar.gz`).
- Giả định sai: README ghi `/kaggle/tmp` là scratch có sẵn — chỉ đúng ở phiên
  tương tác, không đúng ở chế độ Commit (ít nhất trong lần chạy này). Bài học:
  mọi đường dẫn scratch phải tự tạo trước khi dùng.
- Sửa (v1.2, chỉ đổi cell kg-01 + kg-03, 29 cell còn lại nguyên văn): cell kg-03
  thêm `os.makedirs("/kaggle/tmp", exist_ok=True)` +
  `os.makedirs("/kaggle/working", exist_ok=True)` trước vòng đo đĩa; cell kg-01
  ghi chú sửa. Backup bản lỗi: `/tmp/kaggle-tkg-tier-a-v1.ipynb` (thư mục /tmp,
  có thể mất). Kiểm chứng tĩnh: `nbformat.validate` OK, 31 cell, chỉ 2 cell đổi.
- Chạy lại: upload bản v1.2 lên cùng notebook Kaggle, Save & Run All (Commit)
  thành Version #2.

## Version #3 THẤT BẠI — 24/11/2026, đã sửa thành v1.3

- Version #3 chạy được **442,1 giây** rồi lỗi ở cell In [17] (load Qwen 8-bit,
  kg-26): `TypeError: Qwen2ForCausalLM.__init__() got an unexpected keyword
  argument 'load_in_8bit'`. Nguyên nhân: Kaggle cài `transformers==5.20.2`,
  bản này bỏ kwarg `load_in_8bit` của `from_pretrained` (API cũ thời 4.x);
  notebook viết theo API cũ.
- Tiến độ tốt trước khi lỗi (điểm đạt được): env check OK (2× T4, /kaggle/tmp
  2515 GB trống — sửa v1.2 có tác dụng); pip install OK; clone + 4 script OK;
  Dataset.zip + corpus 461.329 dòng SHA khớp; test.json OK; e5 đủ 9 file; index
  thử OK (ntotal 1000, dim 768, tìm kiếm được); **index full build xong chỉ
  sau 3,7 phút** (nhanh hơn nhiều so với ước tính 60–120 phút), ntotal 461329,
  dim 768; embeddings đã xóa, working 3,49 GB / 20 GB; retriever server chạy,
  test query trả 3 docs thật; Qwen tải xong sau 1,0 phút, đủ 4 shard, chat
  template OK. Chỉ còn bước load Qwen + harness là chưa chạy.
- Sửa (v1.3, chỉ đổi cell kg-01 + kg-26 + kg-28): cả 2 chỗ load Qwen (cell
  smoke test kg-26 và harness kg-28) chuyển sang
  `BitsAndBytesConfig(load_in_8bit=True)` + `dtype=torch.bfloat16` — API chuẩn,
  dùng được cả transformers 4.x và 5.x. Áp cùng sửa cho bản Colab (cell-26,
  cell-28) để 2 bản đồng bộ. Kiểm chứng tĩnh: `nbformat.validate` OK, 31 cell,
  chỉ 3 cell đổi, không còn `from_pretrained` nào mang `load_in_8bit` trực
  tiếp, py_compile OK cho cell 25+27.
- Chạy lại: upload bản v1.3 lên cùng notebook Kaggle, Save & Run All (Commit)
  thành Version #4. Lưu ý: lần chạy mới bắt đầu lại từ đầu, nhưng theo log V3
  thì tới bước harness chỉ mất ~7–8 phút (index full 3,7 phút, Qwen 1 phút),
  phần nặng còn lại là harness 200 câu (~2–3,5 giờ).

## Version #4 THẤT BẠI — 25/11/2026, đã sửa thành v1.4

- Version #4 lỗi sau **14,4 giây**, ngay cell đầu tiên (kg-03, kiểm tra môi
  trường): `FileNotFoundError: [Errno 2] No such file or directory:
  'nvidia-smi'` — phiên Kaggle lần này **không cấp GPU** (chạy CPU), nên không
  có lệnh `nvidia-smi`. Đây là rủi ro đã ghi trước (mục "Rủi ro đã biết" số 4:
  Kaggle không đảm bảo cấp đúng T4 x2 lúc cao điểm), không phải lỗi code
  notebook — cell kiểm tra đã dừng đúng như thiết kế fail-fast, chỉ là báo
  bằng traceback thô thay vì câu rõ ràng.
- Cần kiểm tra trước khi chạy lại: **Accelerator phải là GPU T4 x2** (nếu để
  None/CPU thì chạy lại vẫn lỗi y hệt) + Internet On. Nếu đã đặt đúng GPU mà
  vẫn bị cấp phiên CPU thì chạy lại sau (giờ thấp điểm).
- Sửa (v1.4, chỉ đổi cell kg-01 + kg-03): bọc lệnh `nvidia-smi` trong
  try/except `FileNotFoundError` → báo rõ "KHONG CO GPU (khong tim thay
  nvidia-smi — Kaggle cap phien CPU)" và nhắc kiểm tra Accelerator. Kiểm chứng
  tĩnh: `nbformat.validate` OK, 31 cell, chỉ 2 cell đổi, cell 2 py_compile OK.
- Chạy lại: upload bản v1.4 lên cùng notebook Kaggle, kiểm tra Accelerator =
  GPU T4 x2 + Internet On, Save & Run All (Commit) thành Version #5.

## Version #5 THẤT BẠI — 25/11/2026, đã sửa thành v1.5

- Version #5 (Kaggle ghi là Version 4 — 2 lần chạy trước đó không tính version
  vì 1 lần bị hủy, 1 lần chạy interactive) chạy được **733,7 giây** (12m13s),
  GPU T4 x2, rồi lỗi **CUDA out of memory** ở cell harness (chạy 200 câu):
  `torch.OutOfMemoryError: Tried to allocate 222.00 MiB. GPU 1 has a total
  capacity of 14.56 GiB of which 42.81 MiB is free.` Các tiến trình khác đã giữ
  5,02 GiB + 2,43 GiB trên GPU 1, tiến trình harness giữ 7,07 GiB.
- Nguyên nhân: Qwen 8-bit bị load **2 lần** — 1 lần trong kernel (cell smoke
  test, ~7,5 GB, không bao giờ giải phóng) + 1 lần trong tiến trình harness
  riêng (7,07 GB) — cộng server retriever giữ ~2,4 GB trên GPU (e5 + index
  FAISS GPU). Kaggle ghi version này là "thành công" vì cell harness chỉ in
  LOI chứ không báo lỗi ra ngoài; kết quả rỗng (results.jsonl 361 byte,
  traces.jsonl 7.410 byte, tar.gz 3.501 byte, không có summary.json/Hits@1).
- Điểm đạt được trước khi lỗi: GPU có mặt (không còn lỗi phiên CPU), index
  build xong, retriever chạy, Qwen load được (cảnh báo MatMul8bitLt ở ~704s)
  — chỉ tràn VRAM khi harness bắt đầu.
- Sửa (v1.5, chỉ đổi cell kg-01 + kg-08 + kg-26 + kg-29): (1) giải phóng Qwen
  ngay sau smoke test (`del model, tok, inputs, out` + `gc.collect()` +
  `torch.cuda.empty_cache()`); (2) bỏ `--faiss_gpu` khỏi retrieval_launch.sh
  — index FAISS chạy CPU (model e5 vẫn trên GPU vì server hardcode `.cuda()`,
  chỉ index chuyển CPU; truy vấn CPU đủ nhanh cho 200 câu); (3) cell harness
  giờ `raise SystemExit` khi lỗi thay vì chỉ in LOI, để Kaggle ghi nhận thất
  bại thật. Áp cùng sửa cho bản Colab + file draft `week1-prep/tkg-fixes/
  retrieval_launch.sh` (bản nhúng == bản draft). Kiểm chứng tĩnh:
  `nbformat.validate` OK, 31 cell, chỉ 4 cell đổi mỗi bản, py_compile OK cho
  cell Qwen + harness, `bash -n` OK cho launch script.
- Chạy lại: upload bản v1.5 lên cùng notebook Kaggle, kiểm tra Accelerator =
  GPU T4 x2 + Internet On, Save & Run All (Commit) thành Version #6 (Kaggle sẽ
  ghi là Version 5). Ước tính: ~12 phút tới cell harness + ~2–3,5 giờ chạy
  200 câu.

## Version #6 THẤT BẠI — 25/11/2026 (OOM lần 2, đang điều tra trước khi sửa v1.6)

- Version #6 (Kaggle ghi là Version 5, scriptVersionId=373724009) FAILED sau
  **4633,8 giây** (1h17m14s), GPU T4 x2. Lỗi **CUDA out of memory** ở cell
  harness, lần này TRONG LÚC generate (traceback: tier_a_harness.py main
  dòng 531 → run_one_question 441 → generate 326 → model.generate →
  Qwen2Model forward → sdpa_attention_forward): `Tried to allocate 478.00
  MiB. GPU 1 has a total capacity of 14.56 GiB of which 478.81 MiB is free.
  Process 23 has 4.62 GiB memory in use. Including non-PyTorch memory, this
  process has 9.47 GiB memory in use. Of the allocated memory 8.72 GiB is
  allocated by PyTorch, and 633.00 MiB is reserved by PyTorch but
  unallocated.` Lỗi xảy ra ~27 giây sau khi harness bắt đầu load Qwen (log
  chỉ hiện từ 3490,7s trở đi nên không thấy tiến độ các câu trước).
- Điểm đạt được: chạy tới được phần đánh giá (xa hơn Version #5 — lần trước
  lỗi ngay khi load model); có kết quả từng phần: results.jsonl 10,45 kB,
  traces.jsonl 45,42 kB. Câu đầu tiên ghi được: quid 3007134, dự đoán
  "Portugal" vs đáp án "Japan", hit 0, status "answered". Số câu hoàn thành
  chính xác chưa rõ (log không có bộ đếm tiến độ từng câu) — đang đọc file
  kết quả từng phần + log đầy đủ để xác định trước khi sửa.
- Không có summary.json/Hits@1, không có tier-a-results.tar.gz (Output của
  Version 5 có 318 file, 3,74 GB nhưng không có tar.gz). Log:
  https://www.kaggle.com/code/letrieuzzzz/notebook2e15d136d5/log?scriptVersionId=373724009
- Giả thuyết cần kiểm chứng: (1) tiến trình lạ giữ 4,62 GiB trên GPU 1 là gì
  (server e5? kernel? tàn dư build index?) — v1.5 đã giải phóng Qwen kernel
  và chuyển FAISS sang CPU nên cần xem dòng "VRAM sau khi giai phong Qwen"
  trong log đầy đủ; (2) KV cache của prompt dài (tối đa ~14.000 token) trong
  lúc generate có phải thủ phạm chính không. Hướng sửa v1.6 (chưa chốt):
  chuyển cả model e5 của server sang CPU + Qwen 4-bit thay vì 8-bit +
  PYTORCH_CUDA_ALLOC_CONF=expandable_segments — quyết sau khi có bằng chứng.

## Version #6 — KẾT QUẢ ĐIỀU TRA 25/11/2026 + sửa v1.6

- Điều tra xong 25/11 ~10:46 (browser tab Windows, đã đăng nhập): log hiển thị
  trên trang Kaggle bắt đầu từ 3490,7s — các dòng VRAM, smoke test, tiến độ
  câu hỏi trước đó KHÔNG đọc được (file Download Logs không mở được bằng công
  cụ browser); tiến trình giữ 4,62 GiB (Process 23) vẫn CHƯA xác định được là
  gì. Log retriever (output/logs/retriever.log) cho thấy server chạy tốt
  (PID 2088, nhiều GET /health 200 + POST /retrieve_time_batch 200), không có
  dòng nào về GPU/CPU.
- **Kết quả từng phần (results.jsonl, 10,45 kB): 29/200 câu xong thì lỗi ở câu
  thứ 30.** 23 answered, 5 no_answer, 1 retriever_error. **4 hits
  (subset + EM đều 4) → Hits@1 từng phần 4/29 ≈ 13,8% (n=29, CHƯA phải số
  Tier A cuối cùng).** 4 câu đúng: 3053581 (Chuck_Hagel), 3009765 (China),
  3010619 (France), 3020136 (Japan).
- Traces chỉ có 5 (harness chỉ lưu 5 trace đầu theo thiết kế). Trong cả 5,
  lần gọi search đầu tiên của model đều bị từ chối là invalid_action (tham số
  không có dấu ngoặc kép) rồi thử lại thành công. Đáng chú ý: 1 câu trả lời
  là dòng doc truy vấn bị rò ra (quid 3005589); 1 câu sai định dạng
  "<answer>2020" (3040837); 1 lỗi retriever (3049221).
- Chi tiết traceback OOM: _get_initial_cache_position → _flash_attention_forward
  → sdpa_attention_forward trong lúc generate (câu 30). Lỗi giống hệt lặp 3
  lần trong log.
- **Sửa v1.6 (chỉ đổi cell kg-01 + kg-26 + kg-28 + kg-29, áp cả 2 bản):**
  (1) Qwen sang **4-bit NF4** (~3,9 GB thay vì ~7,5 GB; compute dtype bf16)
  ở cả smoke test lẫn harness — độ lệch có chủ ý so với kế hoạch 8-bit, Tier
  A đo ở 4-bit; (2) `PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True` cho
  tiến trình harness (chính thông báo OOM gợi ý, 633 MiB reserved nhưng
  unallocated); (3) in tiến độ từng câu vào log
  ("[i/200] quid=... status=... hit=... (hits x/y)") sau mỗi lần ghi kết quả.
  Server KHÔNG sửa (e5 vẫn trên GPU, FAISS trên CPU) — 4-bit đã giải phóng
  ~3,6 GB, đủ headroom ngay cả khi tiến trình 4,62 GB vẫn còn; sửa server là
  phương án dự phòng nếu Version #7 vẫn OOM. Kiểm chứng tĩnh:
  `nbformat.validate` OK, 31 cell, chỉ 4 cell đổi mỗi bản, py_compile OK cho
  cell 25+27+28, không còn lệnh load 8-bit nào trong code.
- Chạy lại: upload bản v1.6 lên cùng notebook Kaggle, kiểm tra Accelerator =
  GPU T4 x2 + Internet On, Save & Run All (Commit) thành Version #7 (Kaggle
  sẽ ghi là Version 6). Ước tính: ~1 giờ tới cell harness (Version #6 mất
  ~58 phút tới lúc harness load model) + ~2–3,5 giờ chạy 200 câu.

## Báo cáo build notebook (23/11/2026 ~10:08 +07)

- Build theo đúng kế hoạch chuyển đổi 19 bước (mục cuối file), bằng script
  `/tmp/kaggle-build/build_kaggle_notebook.py` (chỉ biến đổi JSON/text, không chạy
  code). File ra: `kaggle-tkg-tier-a.ipynb`, 31 cell (20 code + 11 markdown),
  109.432 byte, id cell `kg-01`…`kg-31`, metadata kernelspec python3 /
  language_info python 3.11, không đính kèm output.
- Kiểm chứng tĩnh (tất cả trên VM, không chạy code):
  - `nbformat.validate`: OK, 31 cell, id duy nhất.
  - 6 file nhúng **byte-identical**: 4 script vs `week1-prep/tkg-fixes/` (diff OK);
    `build_corpus.py` vs `t0-data/build_corpus.py` (diff OK); `tier_a_harness.py`
    vs cell 27 bản Colab (diff OK — không có file harness đã điều chỉnh riêng
    trên VM, chỉ có bản DRAFT cũ hơn).
  - `py_compile` OK (harness + build_corpus); `bash -n` OK cả 4 script shell.
  - Quét toàn bộ notebook: không còn `/content`, `google.colab`, `files.download`,
    `/home/hatch`; không nhắc tới Modal (kiểm tra cả chữ thường). Từ "Colab" còn
    xuất hiện 12 lần nhưng chỉ trong văn bản giải thích (nguồn gốc bản Colab +
    ghi chú lỗi đường dẫn), không còn phụ thuộc chức năng nào của Colab.
  - Kiểm tra đường dẫn: Qwen/Dataset.zip/KG → `/kaggle/tmp` (15 lần nhắc
    `/kaggle/tmp`); mọi thứ cần giữ lại → `/kaggle/working` (72 lần nhắc);
    2 lần `/tmp/` còn lại là `RAY_SESSION_DIR="/tmp/ray_session"` trong 2 script
    train/test (chỉ dùng ở Tier B, không chạy ở Tier A) — thư mục tạm chuẩn của
    Unix, giữ nguyên văn theo script gốc.
  - Kiểm tra từng đường dẫn quan trọng (corpus, e5, index full/thử, Qwen,
    test.json, harness, tarball): tất cả PASS.
- Điểm đổi so với kế hoạch 19 bước (đều đã ghi rõ lý do):
  1. **Bước 9 — corpus dời vào trong repo (đổi lớn, bắt buộc):** kế hoạch ghi
     `CORPUS=/kaggle/working/data/multitq/corpus_full.jsonl` (ngoài repo), nhưng
     `build_index_e5.sh` đọc corpus ở `$PROJECT_ROOT/data/multitq/corpus_full.jsonl`
     — đặt ngoài repo thì script build sẽ không tìm thấy file. Đây là cùng một lỗi
     đường dẫn như bản Colab (bước 11 của kế hoạch đã sửa phần e5, nhưng bước 9 bỏ
     sót phần corpus). Bản Kaggle đặt corpus ở
     `/kaggle/working/TKG-Thinker/data/multitq/corpus_full.jsonl`; kéo theo: trial
     corpus cắt từ đó, `FULL_INDEX` + assert corpus copy + thư mục xóa embeddings
     đều nằm trong repo. Ngân sách đĩa không đổi (mọi thứ vẫn trong
     `/kaggle/working`, chỉ đổi vị trí con). Ghi chú lỗi này cũng được viết vào
     cell 0 của notebook.
  2. **Bước 13 — dọn embeddings chạy cả khi SKIP:** bước xóa `emb_e5.memmap` +
     `embeddings.npy` (2,83 GB) và in dung lượng `/kaggle/working` được đặt ngoài
     nhánh build, nên khi resume sau lần chạy trước bị ngắt giữa chừng thì file
     embeddings còn sót cũng được dọn. (Kế hoạch chỉ ghi xóa sau khi build mới.)
  3. **Bước 16 — harness giữ nguyên văn tuyệt đối:** kể cả chuỗi `(Colab)` trong
     dòng mô tả argparse (chỉ là nhãn hiển thị, không ảnh hưởng hành vi) — sửa nó
     sẽ phá tính byte-identical với bản Colab.
  4. **Bước 3 — kiểm tra đĩa chặt hơn:** ngoài assert `/kaggle/tmp` trống > 25 GB
     còn cảnh báo (không dừng) nếu `/kaggle/working` đã dùng trên 18 GB.
  5. **Bước 13 — cell 21 viết lại có cấu trúc:** thêm hàm `_check_index` để tránh
     lặp lại `faiss.read_index` (hành vi không đổi).
- Còn lại trước khi chạy (không đổi): xác minh SĐT Kaggle; tạo notebook với
  Accelerator GPU T4 x2 + Internet On; upload file `.ipynb`; chạy Save & Run All
  (Commit); lấy `tier-a-results.tar.gz` từ mục Output.

File notebook: `kaggle-tkg-tier-a.ipynb` (đã build xong 23/11/2026 ~10:08 +07; cùng thư mục với file này).
Bản Colab tương ứng: `colab-tkg-tier-a.ipynb` + `colab-tkg-tier-a-README.md`.
Ngày viết README: 23/11/2026 (cập nhật 23/11/2026 ~10:08 sau khi build xong notebook). Trạng thái: **chưa từng chạy** (viết trên VM không có GPU).

## Notebook sẽ làm gì

Đánh giá mô hình nền **Qwen2.5-7B-Instruct (chưa huấn luyện, load 8-bit)** trên
**200 câu MULTITQ** theo đúng vòng lặp agent của TKG-Thinker
(think → plan → search → observation → answer), qua retriever server e5 + FAISS
chạy local trên cùng GPU. Kết quả là điểm xuất phát trước Tier B (mini SFT+GRPO).

**Đây là EVALUATION-ONLY, KHÔNG phải tái hiện TKG-Thinker.** Bài báo dùng SFT + GRPO
trên 8× A800-80GB; ở đây chỉ đo mô hình nền ở 8-bit trên 1 GPU T4 miễn phí.
Không được ghi "tái hiện TKG-Thinker" từ kết quả này.

Đây là **phương án dự phòng** cho bản Colab: đăng nhập Colab bằng tài khoản VNU đang
bị chặn ở trang IdP của trường (`idp.vnu.edu.vn` không tới được từ trình duyệt cloud).
Bản Kaggle này để chạy ngay nếu Triệu chọn Kaggle, hoặc nếu lần thử lại Colab lúc
8h40 sáng 23/11 vẫn thất bại.

## Điều kiện tiên quyết — Triệu PHẢI làm trước (notebook không làm thay được)

1. **Xác minh số điện thoại trên tài khoản Kaggle** (5 phút, làm một lần).
   Chưa xác minh thì Kaggle không mở GPU + internet. Kiểm tra hạn mức còn lại
   bằng lệnh `kaggle quota` (cần ~7 GPU-giờ cho một lần chạy Tier A).
2. **Tạo notebook mới trên Kaggle, bật đúng cài đặt:**
   - Accelerator: **GPU T4 x2** (không chọn P100 — P100 đã nghỉ hưu 15/09/2026,
     Kaggle tự chuyển sang T4 x2).
   - Internet: **On** (bắt buộc — pip install, tải model/dữ liệu đều cần mạng).
   - Language: Python (mặc định).
3. **Upload file `kaggle-tkg-tier-a.ipynb`** (khi đã có) vào notebook Kaggle đó.

## Cách chạy

1. Mở notebook trên Kaggle với đúng cài đặt ở trên.
2. Chạy **Save & Run All** (chế độ Commit/batch): Kaggle chạy toàn bộ notebook
   từ trên xuống dưới, **không cần mở tab** — khác Colab (Colab dừng khi đóng tab).
   Lần chạy tối đa 12 giờ; Tier A ước tính ~4–6,5 giờ nên vừa một phiên.
3. Khi chạy xong, vào mục **Output** của notebook version đã commit, tải
   `tier-a-results.tar.gz` về máy. File này nằm trong `/kaggle/working` nên
   Kaggle tự lưu lại làm output của notebook.
4. Nếu một bước lỗi giữa chừng: xem log của phiên commit đó, sửa đúng chỗ lỗi,
   rồi **Save & Run All lại** — mọi bước nặng đều có guard "output đã tồn tại
   thì bỏ qua" nên chỉ chạy lại từ chỗ lỗi (xem bảng checkpoint bên dưới).
   Lưu ý: file trong `/kaggle/tmp` **mất khi phiên commit kết thúc** (xem mục đĩa),
   nên chạy lại sau khi hết phiên sẽ phải tải lại Qwen (~15 GB) — vẫn trong thời
   gian ước tính.

## Bảng ngân sách đĩa — ĐÃ KIỂM CHỨNG

**Hạn mức đã xác minh: `/kaggle/working` lưu được tối đa 20 GB** (tài liệu Kaggle,
đọc 23/11/2026 qua các nguồn trích dẫn docs Kaggle: "Saved disk (`/kaggle/working`)
20 GB" cho cả CPU, T4 x2 và TPU; `/kaggle/tmp` là scratch, giới hạn thoáng hơn
nhiều — một lần đo độc lập trên phiên T4 báo ~1,1 TB trống, **con số này chưa được
tôi kiểm chứng trực tiếp, cell kiểm tra môi trường trong notebook phải in dung
lượng trống thực tế của `/kaggle/tmp` lúc chạy**).

Các kích thước đã kiểm chứng trên VM (ngày 22/11/2026) hoặc tính trực tiếp:

| Hạng mục | Kích thước | Nguồn |
|---|---|---|
| Qwen2.5-7B-Instruct (bf16, tải về) | ~15,2 GB | README Colab ("~15 GB"); kích thước thật in lúc tải |
| Model e5-base-v2 (9 file) | 0,44 GB | Đã tải về VM, đủ 9 file, hash khớp |
| Index FAISS `e5_Flat.index` | 1,42 GB | Tính: 461.329 × 768 × 4 byte = 1.417.202.688 B |
| Embeddings (`emb_e5.memmap` + `embeddings.npy`) | 2,83 GB | Tính: 2 × 461.329 × 768 × 4 byte = 2.834.405.376 B |
| `corpus_full.jsonl` | 0,054 GB | Đã build trên VM: 56.297.740 B, 461.329 dòng |
| `Dataset.zip` | 0,039 GB | 40.523.681 B, SHA-256 đã khớp |
| `test.json` | 0,018 GB | 19.266.816 B, SHA-256 đã khớp |
| File KG text (train+valid+test.txt) | 0,030 GB | Đo trên VM: 21.664.433 + 4.683.094 + 4.687.686 B |
| Repo TKG-Thinker (clone `--depth 1`) | ~0,01 GB | Đo trên VM: 3,7 MB |
| Kết quả + log (`tier-a-results/`, `logs/`) | ~0,01 GB | Ước tính (kết quả text, vài MB) |

### Kết luận ngân sách — THIẾT KẾ TÁCH ĐĨA LÀ BẮT BUỘC

- **Nếu copy y hệt kiểu Colab (mọi thứ vào `/kaggle/working`): tổng ~20,0 GB — chạm
  đúng hạn mức 20 GB, không còn chỗ trống → KHÔNG chạy được.** (Lưu ý: con số
  "~1,9 GB" cho index trong nhiệm vụ gốc là ước tính cao; tính trực tiếp ra 1,42 GB
  cho file index, và chính 2 file embeddings 2,83 GB mới là phần nặng đi kèm.)
- **Thiết kế dùng cho bản Kaggle (đã tính trong kế hoạch chuyển đổi):**
  - **Giữ trong `/kaggle/working` (~2,0 GB, ~10% hạn mức):** repo + `data/multitq`
    (corpus, test.json, index full 1,42 GB + bản copy corpus) + model e5 (0,44 GB)
    + index thử + log/kết quả + tarball. Những thứ này **cần giữ lại** để dùng cho
    Tier B và để tải về.
  - **Để trong `/kaggle/tmp` (scratch, ~18,1 GB lúc cao điểm):** Qwen (~15,2 GB),
    `Dataset.zip` (xóa ngay sau khi giải nén), file KG text (xóa ngay sau khi build
    corpus), 2 file embeddings 2,83 GB (**xóa ngay sau khi index full được kiểm
    chứng xong** — retriever chỉ cần file `e5_Flat.index` + corpus, không cần
    embeddings). Cell dọn dẹp trong notebook làm việc này, không sửa script gốc.
  - **Cảnh báo:** `shutil.disk_usage("/kaggle/working")` có thể hiện dung lượng của
    filesystem bên dưới chứ KHÔNG phải hạn mức 20 GB đã lưu — notebook phải tự cộng
    kích thước các file trong `/kaggle/working` (cell kiểm tra môi trường làm việc
    này) thay vì tin con số `disk_usage`.

## Các bước trong notebook (giữ nguyên như bản Colab, chỉ đổi đường dẫn/cơ chế chạy)

| # | Bước | Việc chính (bản Kaggle) |
|---|---|---|
| 0 | Kiểm tra môi trường | `nvidia-smi` (phải thấy **2 GPU T4**), RAM, đĩa `/kaggle/working` + `/kaggle/tmp` (in số trống thật), torch/CUDA — fail nhanh nếu không có GPU |
| 1 | Cài đặt | `faiss-gpu transformers accelerate bitsandbytes sentencepiece datasets huggingface_hub uvicorn fastapi requests` + ghi version thực tế vào `logs/versions.txt`. Kaggle đã cài sẵn torch/transformers — chỉ cài phần thiếu, ghi version thật |
| 2 | Clone + script đã sửa | Clone `carryTatum/TKG-Thinker` (HEAD `dde197c`), sao lưu 3 script gốc, nhúng nguyên văn 4 script đã sửa, chỉ điền `PROJECT_ROOT=/kaggle/working/TKG-Thinker` |
| 3 | Dữ liệu | Tải `Dataset.zip` vào `/kaggle/tmp` (kiểm size + SHA-256) → giải nén chỉ file KG text → chạy `build_corpus.py` ra `/kaggle/working/.../corpus_full.jsonl` (461.329 dòng + SHA-256) → tải `test.json` |
| 4 | Model e5 | Tải `intfloat/e5-base-v2` (9 file, ~439 MB) vào `$PROJECT_ROOT/model/e5-base-v2`, kiểm đủ file + kích thước |
| 5 | Build index | Thử trên 1.000 dòng (batch 128, kiểm `ntotal`/`dim` + tìm kiếm thử), rồi build full 461.329 dòng bằng đúng `build_index_e5.sh` đã sửa; **xóa 2 file embeddings sau khi kiểm chứng index** |
| 6 | Retriever server | Chạy `retrieval_launch.sh` đã sửa (nền, cổng 8000), chờ `/health`, test 1 truy vấn thật |
| 7 | Qwen 7B | Tải `Qwen/Qwen2.5-7B-Instruct` (~15 GB) vào **`/kaggle/tmp/models/`**, load 8-bit, smoke test 1 câu trả lời ngắn |
| 8 | Harness Tier A | Chạy `tier_a_harness.py` trên 200 câu phân tầng (seed 42, topk 15, max 8 lượt search, greedy) |
| 9 | Tải kết quả | Nén `tier-a-results/` + `logs/` thành `/kaggle/working/tier-a-results.tar.gz` (**không dùng `files.download`** — Kaggle tự lưu output của notebook đã commit) |

## Thời gian ước tính (T4 x2 Kaggle)

Giữ nguyên ước tính của bản Colab (chưa đo thực tế):

| Bước | Ước tính | Ghi chú |
|---|---|---|
| 0. Env check | ~1 phút | |
| 1. pip install | ~5–10 phút (lần đầu); ~1 phút (chạy lại) | Chủ yếu `faiss-gpu` + `bitsandbytes` |
| 2. Clone + script | ~1–2 phút | |
| 3. Dữ liệu + corpus | ~3–5 phút | Build corpus là xử lý text 461k dòng |
| 4. e5 download | ~1–2 phút | 439 MB |
| 5. Index thử | ~2–4 phút | Load model + encode 1.000 dòng |
| 5. Index full | **~60–120 phút** | Bước nặng nhất: encode 461.329 docs; script build đặt `CUDA_VISIBLE_DEVICES=0,1` nên trên Kaggle có thể dùng cả 2 GPU để encode (DataParallel) — nhanh hơn Colab |
| 6. Retriever server | ~2–4 phút | Load e5 + index + corpus |
| 7. Qwen download + load | ~5–15 phút tải + ~2–4 phút load | 15 GB |
| 8. Harness 200 câu | **~2–3,5 giờ** | Chạy tuần tự trên GPU 0, tối đa 9 lần sinh/câu, 8-bit ~15–25 token/s; in tiến độ mỗi 20 câu |
| 9. Nén kết quả | ~2–5 phút | |
| **Tổng cộng** | **~4–6,5 giờ** | Vừa trong giới hạn phiên Kaggle 12 giờ, còn dư cho 1 lần chạy lại bước nặng nhất. Một lần chạy tốn ~4–6,5 trên 30 GPU-giờ/tuần |

Các con số trên là ước tính từ thông số phần cứng (T4 16 GB) và kích thước dữ liệu,
**chưa đo thực tế** — ghi lại thời gian thật từng bước khi chạy để hiệu chỉnh cho Tier B.

## Checkpoint để resume

| Bước | Checkpoint (file tồn tại → bỏ qua) | Cách resume |
|---|---|---|
| Clone | `/kaggle/working/TKG-Thinker/.git` | Chạy lại cell clone — tự bỏ qua |
| Script đã sửa | File script + `scripts/original_backup/` | Chạy lại các cell `%%writefile` (ghi đè giống hệt) |
| Dataset.zip | Size 40.523.681 + SHA-256 khớp (trong `/kaggle/tmp`) | Chạy lại cell tải — tự bỏ qua (mất file nếu hết phiên → tải lại) |
| corpus_full.jsonl | 461.329 dòng + SHA-256 khớp (trong `/kaggle/working`) | Chạy lại cell build — tự bỏ qua (file cũ sai hash sẽ bị build lại) |
| test.json | Size 19.266.816 + SHA-256 khớp | Chạy lại cell tải — tự bỏ qua |
| e5-base-v2 | Đủ 9 file + kích thước khớp | `snapshot_download` tự bỏ qua file đã có |
| Index thử | `index_trial/e5/e5_Flat.index` | Chạy lại cell — tự bỏ qua |
| Index full | `index_full/e5/e5_Flat.index` với `ntotal == 461329` | Chạy lại cell — tự bỏ qua |
| Retriever server | `GET /health` trả `{"status": "ok"}` | Chạy lại cell — tự bỏ qua nếu server còn chạy |
| Qwen | `config.json` + file `model-*.safetensors` (trong `/kaggle/tmp`) | `snapshot_download` tự bỏ qua; **mất khi hết phiên commit → tải lại ~15 GB** |
| Harness 200 câu | `tier-a-results/results.jsonl` (cờ `--resume`) | Chạy lại cell — bỏ qua các `quid` đã có, ghi nối tiếp |
| Kết quả | `/kaggle/working/tier-a-results.tar.gz` | Chạy lại cell nén — ghi đè |

**Lưu ý:** chỉ file trong `/kaggle/working` mới được Kaggle lưu lại làm output của
notebook đã commit. Mọi thứ trong `/kaggle/tmp` (Qwen, Dataset.zip, file KG,
embeddings) **mất khi phiên commit kết thúc** — đó là cái giá của thiết kế tách đĩa,
và đã tính trong thời gian ước tính.

## Rủi ro đã biết

1. **Rủi ro lớn nhất: đĩa `/kaggle/working` chật.** Bản port ngây thơ (mọi thứ vào
   working) chạm đúng 20 GB. Chỉ thiết kế tách đĩa ở trên mới chạy được. Nếu lúc
   chạy cell kiểm tra môi trường báo `/kaggle/tmp` không đủ chỗ (con số ~1,1 TB
   trống chỉ là đo độc lập, chưa kiểm chứng), dừng lại và báo cáo — phương án dự
   phòng là tách Qwen thành Kaggle Dataset riêng rồi attach dạng input (chưa làm
   sẵn, cần làm thêm).
2. **Chưa xác minh số điện thoại = không có GPU/internet.** Đây là việc duy nhất
   notebook không làm thay được; kiểm tra trước khi bấm Save & Run All.
3. **Hạn mức GPU 30 giờ/tuần (reset thứ Bảy 00:00 UTC), phiên 12 giờ.** Một lần
   chạy Tier A tốn ~4–6,5 giờ. Tier A + Tier B + tuần 5 phải vừa trong 30 giờ/tuần,
   nếu không trải sang 2 tuần.
4. **Kaggle không đảm bảo cấp đúng T4 x2 lúc cao điểm** (có thể chỉ cấp CPU).
   Cell 0 fail nhanh với thông báo rõ ràng; thử lại sau.
5. **`faiss-gpu` có thể lỗi wheel/CUDA** tùy phiên bản CUDA của image Kaggle. Cell
   cài đặt kiểm tra import ngay sau khi cài. Dự phòng: `pip install faiss-cpu`
   rồi chạy retriever **không** dùng `--faiss_gpu` (sửa 1 cờ trong
   `retrieval_launch.sh`); build index không bị ảnh hưởng vì script build không
   dùng `--faiss_gpu`.
6. **VRAM chật trên GPU 0:** Qwen 8-bit ~7,5 GB + retriever server ~2–2,5 GB
   (e5 fp16 + index FAISS trên GPU 1,4 GB + bộ nhớ tạm 1 GB) ≈ 10–11 GB trên
   15–16 GB. Nếu OOM khi đánh giá: khởi động lại server **không** có `--faiss_gpu`
   (index chạy trên CPU, chậm hơn nhưng giải phóng ~2,4 GB VRAM). GPU thứ 2 chỉ
   dùng lúc encode index (DataParallel trong `index_builder.py`), không dùng cho
   LLM/retriever — đã ghi rõ lý do trong notebook (giữ mọi thứ trên 1 GPU cho
   đơn giản và tránh lỗi đồng bộ; GPU 2 chỉ là phần tăng tốc encode).
7. **`bitsandbytes` lệch version với torch** có thể làm `load_in_8bit` lỗi. Version
   thực tế ghi trong `logs/versions.txt` — kiểm tra file này đầu tiên khi gặp lỗi
   load model.
8. **`build_index_e5.sh` ghi `CUDA_VISIBLE_DEVICES=0,1`.** Trên Kaggle là đúng
   (T4 x2); giữ nguyên, không sửa.
9. **Hash không khớp thì dừng lại, đừng bypass.** Mọi bước tải/build đều assert
   kích thước + SHA-256 kỳ vọng (Dataset.zip, corpus, test.json, 9 file e5).
   Nếu lệch: xóa file đó và chạy lại cell.
10. **A1 còn một phần chưa chắc:** prompt dùng chat template Qwen (system =
    `instruction.txt`, user = `"Question: ..."`) là tái dựng tốt nhất từ code repo
    (`rl_dataset.py:128-129`); cấu trúc message gốc trong parquet của tác giả
    không có trong repo. Nếu kết quả bất thường (tỉ lệ `parse_fail`/`no_answer`
    cao, model không ra đúng định dạng tag), thử lại với `--prompt-style plain`
    (text thuần, như bản DRAFT) và so sánh.
11. **Chế độ Commit chạy không tương tác:** không dùng `files.download` (chỉ có
    trên Colab), không dùng widget/input. Mọi output cần giữ đều phải nằm trong
    `/kaggle/working` trước khi notebook kết thúc.

## Giả định A1–A8: đã giải quyết được gì

(Giữ nguyên như bản Colab — xem bảng trong cell markdown "8. Harness Tier A"
của notebook Colab và file `colab-tkg-tier-a-README.md`.)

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

## Những điểm khác bản Colab

| # | Điểm khác | Bản Colab | Bản Kaggle |
|---|---|---|---|
| 1 | Đường dẫn làm việc | `/content` | `/kaggle/working` (giữ lại) + `/kaggle/tmp` (scratch) |
| 2 | Hạn mức đĩa | Không có hạn mức cứng (Colab chỉ cảnh báo) | 20 GB cho `/kaggle/working` — bắt buộc thiết kế tách đĩa (Qwen + file tạm sang `/kaggle/tmp`) |
| 3 | Chế độ chạy | Chạy tương tác từng cell, **giữ tab mở** (đóng tab là dừng) | **Save & Run All (Commit)** — chạy batch, đóng tab vẫn chạy tới 12 giờ |
| 4 | Tải kết quả | `files.download` ngay sau khi xong | Nén ra `/kaggle/working/tier-a-results.tar.gz`, tải từ mục Output của notebook đã commit |
| 5 | GPU | 1× T4 (16 GB), không đảm bảo có GPU | T4 x2 (2×16 GB); dùng GPU 0 cho LLM + retriever, GPU 1 chỉ tăng tốc encode index (DataParallel); `CUDA_VISIBLE_DEVICES=0,1` trong script build là đúng trên Kaggle |
| 6 | RAM | ~12 GB | ~29–30 GB (T4 x2) |
| 7 | Cài đặt | Cài đủ 11 gói (Colab thiếu nhiều) | Kaggle đã có sẵn torch/transformers — chỉ cài phần thiếu, vẫn ghi version thật |
| 8 | Kiểm tra đĩa | Assert `free > 30 GB` trên `/content` | In dung lượng trống thật của cả `/kaggle/working` và `/kaggle/tmp` + tự cộng kích thước file trong working (vì `disk_usage` có thể không phản ánh hạn mức 20 GB) |
| 9 | Dọn dẹp | Không cần (Colab xóa hết khi hết phiên) | Xóa `Dataset.zip`, file KG text, 2 file embeddings sau khi dùng xong để giữ `/kaggle/working` ~2 GB |
| 10 | Resume sau khi hết phiên | Không có (mất hết `/content`) | Kết quả + corpus + index + e5 còn trong `/kaggle/working` (output đã lưu); chỉ Qwen + file tạm phải tải lại |

## Những gì KHÔNG được đổi

- **4 script đã sửa + `build_corpus.py` nhúng nguyên văn** trong notebook — chỉ được
  điền `PROJECT_ROOT` (cell sed đã làm). Muốn sửa gì thì sửa ở `week1-prep/tkg-fixes/`
  trên VM rồi build lại notebook, không sửa trực tiếp trên Kaggle.
- **Các giá trị kỳ vọng đã kiểm chứng:** Dataset.zip 40.523.681 byte / SHA-256
  `0705705e…`; corpus 461.329 dòng / SHA-256 `8ea0fae8…`; test.json 19.266.816 byte /
  SHA-256 `d9bf3bf2…`; e5 đủ 9 file với kích thước trong notebook.
- **Thiết kế đánh giá:** mẫu 200 câu phân tầng (equal 63, before_after 41, first_last 38,
  after_first 23, before_last 23, equal_multi 12), seed 42, topk 15, max_turns 8,
  max_new_tokens 512, greedy. Đổi bất kỳ số nào cũng phải ghi rõ trong báo cáo vì
  làm mất tính so sánh.
- **Chấm điểm:** metric chính là subset check của repo; không được thay bằng EM "khớp
  bất kỳ gold nào" của bản DRAFT làm metric chính (nó cho MISS sai với đáp án nhiều
  item đúng).
- **Không chạy `train_grpo_tkg.sh` / `test_grpo_multitq_qwen.sh` ở Tier A** — hai file
  này chỉ có mặt trong repo để chuẩn bị cho Tier B (cần checkpoint sau huấn luyện).
- **Không ghi "tái hiện TKG-Thinker"** từ kết quả Tier A; không dùng Modal; không dùng
  API trả phí.

## Kế hoạch chuyển đổi từ bản Colab (để build `kaggle-tkg-tier-a.ipynb` sau khi duyệt)

Chuyển đổi cơ học từ `colab-tkg-tier-a.ipynb` (31 cell), giữ nguyên thứ tự và nội
dung các bước, chỉ thay đổi những điểm sau:

1. **Đổi đường dẫn toàn cục:** `/content` → `/kaggle/working`, TRỪ các đường dẫn
   sau chuyển sang `/kaggle/tmp`: `models/Qwen2.5-7B-Instruct`, `data/Dataset.zip`,
   `data/multitq-kg/`, (file embeddings sinh ra trong `index_full/e5/` thì xóa
   sau bước 5 thay vì dời). `PROJECT_ROOT=/kaggle/working/TKG-Thinker`.
2. **Cell 0 (markdown giới thiệu):** viết lại cho Kaggle (Save & Run All, T4 x2,
   tách đĩa, link README này).
3. **Cell 2 (env check):** đổi `shutil.disk_usage("/content")` thành in cả
   `/kaggle/working` và `/kaggle/tmp`; bỏ assert `free > 30 GB`, thay bằng:
   assert scratch `/kaggle/tmp` còn trống > 25 GB, và tự cộng kích thước file
   trong `/kaggle/working` rồi cảnh báo nếu vượt 18 GB (để chừa 2 GB headroom).
   Kiểm tra `torch.cuda.device_count() == 2` (ghi rõ nếu chỉ thấy 1 GPU thì vẫn
   chạy được, chỉ mất tăng tốc encode).
4. **Cell 4 (pip install):** giữ danh sách gói; thêm ghi chú "Kaggle đã cài sẵn
   torch/transformers — pip sẽ bỏ qua phần đã có"; giữ nguyên việc ghi
   `logs/versions.txt` + kiểm tra import `faiss`/`bitsandbytes`.
5. **Cell 5 (markdown bước 2):** đổi `/content/TKG-Thinker` → `/kaggle/working/TKG-Thinker`.
6. **Cell 6–11 (clone + 4 script + sed/chmod):** chỉ đổi đường dẫn; nội dung 4
   script nhúng **nguyên văn, byte-identical** với file gốc trong
   `week1-prep/tkg-fixes/` (kiểm chứng bằng diff sau khi trích từ notebook).
   `sed` điền `PROJECT_ROOT=/kaggle/working/TKG-Thinker`.
7. **Cell 13 (Dataset.zip):** `ZIP=/kaggle/tmp/data/Dataset.zip`; giải nén chỉ
   file KG text vào `/kaggle/tmp/data/multitq-kg/`; giữ nguyên kiểm size + SHA-256.
8. **Cell 14 (`build_corpus.py`):** nhúng nguyên văn, byte-identical với file gốc
   trong `t0-data/`; đổi `%%writefile` sang `/kaggle/working/build_corpus.py`.
9. **Cell 15 (build corpus):** `CORPUS=/kaggle/working/data/multitq/corpus_full.jsonl`,
   `--kg-dir /kaggle/tmp/data/multitq-kg`; giữ nguyên kiểm 461.329 dòng + SHA-256;
   thêm bước xóa `Dataset.zip` + 3 file KG text sau khi corpus khớp hash.
10. **Cell 16 (test.json):** `TEST=/kaggle/working/data/multitq/test.json`; giữ
    nguyên kiểm size + SHA-256.
11. **Cell 18 (e5):** `E5_DIR=/kaggle/working/TKG-Thinker/model/e5-base-v2`
    (đúng vị trí `build_index_e5.sh` và `retrieval_launch.sh` đọc); giữ nguyên
    kiểm đủ 9 file + kích thước.
12. **Cell 20 (index thử):** đường dẫn sang `/kaggle/working`; giữ nguyên batch 128,
    kiểm `ntotal == 1000`, `dim == 768`, tìm kiếm thử.
13. **Cell 21 (index full):** giữ nguyên (chạy đúng `build_index_e5.sh`); sau khi
    assert `ntotal == 461329` + `dim == 768` và corpus đã copy sang `index_full/`,
    **thêm bước xóa** `emb_e5.memmap` + `embeddings.npy` trong `index_full/e5/`
    (giải phóng 2,83 GB) và in dung lượng `/kaggle/working` sau dọn dẹp.
14. **Cell 23 (retriever server):** đổi `LOG=/kaggle/working/logs/retriever.log`;
    giữ nguyên chờ `/health` 300s + test 1 truy vấn.
15. **Cell 25 (Qwen):** `QWEN_DIR=/kaggle/tmp/models/Qwen2.5-7B-Instruct`; giữ
    nguyên kiểm `config.json` + `model-*.safetensors`, load 8-bit, smoke test.
16. **Cell 27 (harness):** nhúng nguyên văn `tier_a_harness.py` từ bản Colab
    (đã điều chỉnh A3/A4/A5/A6/A7/A8, cờ `--prompt-style plain` dự phòng cho A1);
    đổi `%%writefile` sang `/kaggle/working/tier_a_harness.py`.
17. **Cell 28 (chạy harness):** đổi `--model-path /kaggle/tmp/models/Qwen2.5-7B-Instruct`,
    `--test-json /kaggle/working/data/multitq/test.json`,
    `--instruction /kaggle/working/TKG-Thinker/instruction.txt`,
    `--out-dir /kaggle/working/tier-a-results`; giữ nguyên `--resume` và các tham số.
18. **Cell 30 (kết quả):** bỏ `from google.colab import files` + `files.download`;
    thay bằng nén ra `/kaggle/working/tier-a-results.tar.gz` và in hướng dẫn lấy
    file từ mục Output của notebook đã commit.
19. **Metadata notebook:** `nbformat` 4.5, giữ nguyên cell id của bản Colab
    (đổi tiền tố cho rõ nguồn Kaggle nếu cần), `kernelspec` python3, `language_info`
    python. Không đính kèm output trong file `.ipynb` (chạy xong mới có output).

## Kiểm chứng bắt buộc sau khi build notebook (tĩnh, trên VM, không chạy code)

- `nbformat.validate`: OK, 31 cell, id duy nhất.
- 6 file nhúng nguyên văn (`retrieval_launch.sh`, `build_index_e5.sh`,
  `train_grpo_tkg.sh`, `test_grpo_multitq_qwen.sh`, `build_corpus.py`,
  `tier_a_harness.py`) **byte-identical** với file gốc trên VM (so bằng diff sau
  khi trích từ notebook).
- `py_compile` OK cho `tier_a_harness.py` + `build_corpus.py` trích từ notebook;
  `bash -n` OK cho cả 4 script shell.
- Không còn chuỗi `/content` nào trong notebook; không còn `google.colab` hay
  `files.download`; mọi đường dẫn Qwen/Dataset.zip/KG đều trỏ `/kaggle/tmp`;
  mọi thứ cần giữ lại đều trỏ `/kaggle/working`.
- Notebook tự chứa (self-contained): không trỏ tới bất kỳ đường dẫn `/home/hatch`
  nào trên VM; mọi dữ liệu/model đều tải lại từ nguồn công khai trong notebook.
- Không nhắc tới Modal; không có bước tốn tiền.

## File kết quả sau khi chạy (lưu lại)

- `tier-a-results/summary.json` — Hits@1 tổng + theo `qtype`/`answer_type`/`time_level`, số lượt search trung bình, `status_counts`.
- `tier-a-results/results.jsonl` — 1 dòng/câu (quid, câu hỏi, gold, dự đoán, hit, status, số lượt search).
- `tier-a-results/traces.jsonl` — 5 trace mẫu đầy đủ (prompt + từng lượt sinh + observation).
- `logs/retriever.log` — log server retriever; `logs/versions.txt` — version thư viện thực tế đã cài.
- `tier-a-results.tar.gz` — nén toàn bộ `tier-a-results/` + `logs/`, tải từ mục Output của notebook đã commit.

## Version #7 THÀNH CÔNG — 26/11/2026 (Kaggle Version 6)

- **"Successfully ran in 24651.0s"** (scriptVersionId 373897967), GPU T4 x2.
  Bản sửa v1.6 (Qwen 4-bit NF4 + expandable_segments + in tiến độ) chạy hết
  200/200 câu, không còn OOM.
- **Kết quả Tier A (số notebook in ra, đọc từ log): Hits@1 subset 0,2700
  (54/200), EM kiểu reward 0,2200 (44/200).** Đây là baseline đánh giá
  (evaluation-only) của model gốc Qwen2.5-7B-Instruct ở 4-bit NF4 — KHÔNG
  phải tái hiện TKG-Thinker (bài báo SFT+GRPO đạt 0,855 trên MULTITQ). Số
  cần đối chiếu lại từ summary.json trong tier-a-results.tar.gz (18.727 B)
  sau khi tải về được — lần bấm Download trên tab không được công cụ browser
  xác nhận, đang chờ Triệu kiểm tra thư mục Downloads / tự bấm tải.
- Tiến độ giữa chừng (đọc từ log khi theo dõi đêm 25–26/11): [171/200] 46
  hits; [177/200] 47 hits; [181/200] 47 hits; tạm [180/200] Hits@1 subset
  0,2611 / EM 0,2167.

- Chi tiết kết quả (đọc từ summary cuối log, chờ đối chiếu tarball):
  - Status: answered 128, no_answer 72; trung bình 2,385 lần search/câu.
  - Theo loại câu hỏi (subset): equal 0,4603 (29/63); before_after 0,3415
    (14/41); equal_multi 0,3333 (4/12); first_last 0,1579 (6/38);
    before_last 0,0435 (1/23); after_first 0,0000 (0/23) — các câu hỏi cần
    thứ tự thời gian (after_first, before_last) là nơi model gốc yếu nhất.
  - Theo loại đáp án: entity 0,3262 (46/141), time 0,1356 (8/59).
  - Theo mức thời gian: day 0,2403 (31/129), month 0,2571 (9/35),
    year 0,3889 (14/36).
  - Harness chạy 402,6 phút, exit code 0; tổng runtime 6 giờ 50 phút 51 giây.
  - Dòng cuối: [200/200] quid=3023161 no_answer hit=0 (hits 54/200).

- **ĐỐI CHIẾU XONG 26/11 tối từ tarball** (Triệu gửi
  tier-a-results__5_.tar.gz, SHA-256
  9cba863164e1fe877d3895d905e83ce83c7a8ac6797c4f08379add773b2f1836; bản giải
  nén lưu ở `t0-data/tier-a-results-v7/`): đếm lại độc lập từ
  results.jsonl (200 bản ghi) khớp tuyệt đối summary.json — hit_subset 54,
  hit_em 44, answered 128 / no_answer 72, mean_search 2,385, per-qtype khớp
  từng số. **Lưu ý nhãn cũ:** trường "backend"/"note" trong summary.json vẫn
  ghi "8-bit" (chuỗi cứng trong harness, quên sửa ở v1.6) — lần chạy thật là
  **4-bit NF4**; khi trích số phải ghi 4-bit.
- Môi trường lần chạy (logs/versions.txt): torch 2.11.0+cu130,
  transformers 5.20.2, accelerate 1.15.0, bitsandbytes 0.50.2,
  faiss-gpu 1.16.0, datasets 4.8.5, huggingface_hub 1.33.0.
