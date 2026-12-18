#!/bin/bash
# retrieval_launch.sh — DRAFT ĐÃ SỬA cho T0 (TKG-Thinker)
#
# Gốc: tkg-repo/scripts/retrieval_launch.sh (HEAD dde197c).
# SỬA DUY NHẤT 1 LỖI (Bug 1): dòng gọi python trỏ tới file không tồn tại
#   retriever/tkg_retriever.py  ->  retriever/tkg_retriever_sever.py
# (tên file thật trong repo là "sever" — lỗi chính tả của "server"; xem T0-fixes.md).
# Mọi thứ khác giữ nguyên file gốc: index e5, corpus ở data/multitq/index_full/,
# topk 15 (đúng bài báo).
# SỬA 25/11/2026 (v1.5): BỎ --faiss_gpu — Version #5 OOM ở cell harness vì GPU
# đầy (Qwen kernel + Qwen harness + server); index FAISS chạy CPU (Flat index
# 461k vector, truy vấn CPU vẫn đủ nhanh cho 200 câu). Model e5 vẫn trên GPU
# (server hardcode .cuda(), không có cơ chế chuyển CPU) — chỉ index chuyển CPU.
#
# ĐIỀU KIỆN CHẠY TRƯỚC: đã chạy build_index_e5.sh (file mới trong thư mục này) để có
#   data/multitq/index_full/e5/e5_Flat.index
#   VÀ data/multitq/index_full/corpus_full.jsonl (script build đã copy corpus tới đó).
# PROJECT_ROOT: sửa /path/to/tkg-thinker thành đường dẫn thật ở T0.
# Retriever chạy FastAPI trên cổng 8000 (tkg_retriever_sever.py, dòng uvicorn.run cuối
# file); train/test script trỏ tới http://127.0.0.1:8000.

PROJECT_ROOT=/path/to/tkg-thinker

INDEX_DIR=$PROJECT_ROOT/data/multitq/index_full/e5
index_file=$INDEX_DIR/e5_Flat.index
corpus_file=$PROJECT_ROOT/data/multitq/index_full/corpus_full.jsonl
retriever_name=e5
retriever_path=$PROJECT_ROOT/model/e5-base-v2

echo "========== Launching TKG Retriever =========="
echo "Index file: $index_file"
echo "Corpus file: $corpus_file"
echo "Retriever model: $retriever_path"
echo "============================================="

python "$PROJECT_ROOT/retriever/tkg_retriever_sever.py" \
    --index_path "$index_file" \
    --corpus_path "$corpus_file" \
    --topk 15 \
    --retriever_model "$retriever_path"
