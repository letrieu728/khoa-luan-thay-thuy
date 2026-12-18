#!/bin/bash
# build_index_e5.sh — FILE MỚI cho T0 (TKG-Thinker)
#
# Gốc: chép từ tkg-repo/scripts/build_index_bge.sh (HEAD dde197c), đổi sang e5.
# Lý do cần file mới (Bug 3): repo chỉ có script build index cho BGE, không có cho e5,
# trong khi retrieval_launch.sh đọc index e5 (data/multitq/index_full/e5/e5_Flat.index).
#
# Những gì đã đổi so với build_index_bge.sh (xem T0-fixes.md để đối chiếu từng dòng):
#   - retriever_name: bge -> e5
#   - retriever_model: $PROJECT_ROOT/model/bge-m3 -> $PROJECT_ROOT/model/e5-base-v2
#   - save_dir: .../index_full/bge -> .../index_full/e5
#   - --pooling_method mean: GIỮ NGUYÊN từ script BGE gốc (đã là mean); giá trị này
#     đúng cho e5 (MODEL2POOLING["e5"]="mean" trong retriever/index_builder.py;
#     retriever lúc chạy cũng hardcode pooling "mean" — hai bên khớp nhau)
#   - CUDA_VISIBLE_DEVICES: 0,1,2,3,4,5,6,7 -> 0,1 (Kaggle T4 x2, gói miễn phí)
#   - THÊM bước cuối: copy corpus_full.jsonl vào data/multitq/index_full/ vì
#     retrieval_launch.sh đọc corpus ở đó (trong khi script build đọc corpus ở
#     data/multitq/corpus_full.jsonl) — đây là phần sửa Bug 2 (lệch đường dẫn corpus).
#
# ĐIỀU KIỆN CHẠY TRƯỚC:
#   1. Đã có data/multitq/corpus_full.jsonl (dựng từ MULTITQ train/dev/test.json ở T0;
#      file JSON đã tải sẵn về prep-2026-11-22/multitq/ tối 22/11/2026).
#   2. Model e5 đã tải sẵn vào $PROJECT_ROOT/model/e5-base-v2 — index_builder.py đặt
#      HF_HUB_OFFLINE=1 và load model với local_files_only=True nên KHÔNG tải từ mạng.
#      TODO ở T0: xác nhận HF repo id của model e5-base-v2 (thường là intfloat/e5-base-v2
#      — CHƯA kiểm chứng trong repo này) rồi tải về trước khi chạy script này.
#   3. Cần GPU (index_builder.py gọi model.cuda(); --faiss_gpu bật khi có GPU).
#
# GHI CHÚ HIỆU NĂNG: --batch_size 512 giữ nguyên từ script BGE. Nếu OOM trên T4 16GB
# thì giảm xuống 128 (không đổi kết quả, chỉ chậm hơn). Tên file index sinh ra là
# "e5_Flat.index" (index_builder.py đặt tên theo f"{retrieval_method}_{faiss_type}.index"),
# khớp đúng tên file retrieval_launch.sh đọc.

PROJECT_ROOT=/path/to/tkg-thinker

corpus_file=$PROJECT_ROOT/data/multitq/corpus_full.jsonl
save_dir=$PROJECT_ROOT/data/multitq/index_full/e5
retriever_name=e5
retriever_model=$PROJECT_ROOT/model/e5-base-v2

mkdir -p "$save_dir"

echo "========== Building E5 Index =========="
echo "Corpus file: $corpus_file"
echo "Save directory: $save_dir"
echo "Model: $retriever_model"
echo "=========================================="

CUDA_VISIBLE_DEVICES=0,1 python "$PROJECT_ROOT/retriever/index_builder.py" \
    --retrieval_method "$retriever_name" \
    --model_path "$retriever_model" \
    --corpus_path "$corpus_file" \
    --save_dir "$save_dir" \
    --use_fp16 \
    --max_length 256 \
    --batch_size 512 \
    --pooling_method mean \
    --faiss_type Flat \
    --save_embedding

# Đồng bộ đường dẫn corpus với retrieval_launch.sh (Bug 2):
# launch script đọc corpus ở data/multitq/index_full/corpus_full.jsonl.
mkdir -p "$PROJECT_ROOT/data/multitq/index_full"
cp "$corpus_file" "$PROJECT_ROOT/data/multitq/index_full/corpus_full.jsonl"
echo "Corpus also copied to: $PROJECT_ROOT/data/multitq/index_full/corpus_full.jsonl"
echo "Index built: $save_dir/e5_Flat.index"
