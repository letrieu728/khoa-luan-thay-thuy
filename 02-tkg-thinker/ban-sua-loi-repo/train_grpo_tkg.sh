#!/bin/bash
# train_grpo_tkg.sh — DRAFT ĐÃ SỬA cho T0/Tier B (TKG-Thinker, gói miễn phí)
#
# Gốc: tkg-repo/scripts/train_grpo_tkg.sh (HEAD dde197c).
# Sửa 3 lỗi/lệch so với bài báo (Bug 4) + chuyển sang cấu hình 1 GPU gói miễn phí.
# MỌI ĐIỂM LỆCH BÀI BÁO ĐỀU GHI RÕ Ở ĐÂY — đây là độ lệch CÓ CHỦ Ý cho gói miễn phí,
# không phải tái hiện ngang hàng với bài báo (bài báo dùng 8x A800-80GB).
# Chi tiết từng sửa chữa + trích dẫn dòng gốc: xem T0-fixes.md.
#
# CẢNH BÁO OOM: GRPO full-parameter 7B trên 1 GPU T4 16GB có nguy cơ tràn VRAM cao
# dù đã bật param/grad/optimizer offload. Nếu OOM ở T0: (1) thử cấu hình 2 GPU Kaggle
# T4 x2 (n_gpus_per_node=2, CUDA_VISIBLE_DEVICES=0,1, giữ nguyên các batch size dưới
# đây), (2) nếu vẫn OOM thì bỏ GRPO, chỉ làm SFT-LoRA theo kế hoạch Tier B đã chốt.
# Các giá trị batch size dưới đây là NHÁP cho 1 GPU 16GB, cần kiểm chứng ở T0.
#
# ĐIỀU KIỆN CHẠY TRƯỚC:
#   - Đã có data/multitq/train.parquet + test.parquet (chuyển từ train.json/test.json
#     đã tải về prep-2026-11-22/multitq/ — repo không kèm script chuyển đổi, T0 tự viết).
#   - Retriever đang chạy ở http://127.0.0.1:8000 (retrieval_launch.sh đã sửa).
#   - Model Qwen2.5-7B-Instruct tải sẵn (HF id Qwen/Qwen2.5-7B-Instruct).
#   - Kaggle: bật Internet = On; Colab: KHÔNG khuyến nghị cho Tier B (xem T0-fixes.md).

PROJECT_ROOT=/path/to/tkg-thinker

export DATA_DIR="$PROJECT_ROOT/data/multitq"

WAND_PROJECT='TKG-Thinker-Multitq-2'

# SỬA (gói miễn phí, 1 GPU): giới hạn đúng 1 GPU, đặt trước khối echo để log in đúng
# GPU dùng. Gốc không đặt biến này (dùng hết GPU máy) + trainer.n_gpus_per_node=8.
export CUDA_VISIBLE_DEVICES=0

echo "========== TKGQA GRPO TRAINING LAUNCHED =========="
echo "Host: $(hostname)"
echo "GPUs: $CUDA_VISIBLE_DEVICES"
echo "Workdir: $(pwd)"
echo "=================================================="

ray stop >/dev/null 2>&1

export RAY_SESSION_DIR="/tmp/ray_session"
rm -rf $RAY_SESSION_DIR

unset RAY_ADDRESS
export RAY_ADDRESS=local

ulimit -n 65535

# SỬA (Bug 4a): bản base -> bản Instruct theo bài báo (gốc dòng 25: 'Qwen/Qwen2.5-7B').
export BASE_MODEL='Qwen/Qwen2.5-7B-Instruct'
export EXPERIMENT_NAME='tkg-grpo-qwen2.5-7b-instruct'

# (CUDA_VISIBLE_DEVICES=0 đã đặt ở trên, trước khối echo.)

export VLLM_ATTENTION_BACKEND=XFORMERS

PYTHONUNBUFFERED=1 python3 -m verl.trainer.main_ppo_tkg \
    data.train_files=$DATA_DIR/train.parquet \
    data.val_files=$DATA_DIR/test.parquet \
    data.train_data_num=null \
    data.val_data_num=4096 \
    data.train_batch_size=32 \
    data.val_batch_size=128 \
    data.max_prompt_length=13824 \
    data.max_response_length=512 \
    data.max_start_length=2048 \
    data.max_obs_length=1024 \
    data.shuffle_train_dataloader=True \
    algorithm.adv_estimator=grpo \
    actor_rollout_ref.model.path=$BASE_MODEL \
    actor_rollout_ref.model.enable_gradient_checkpointing=true \
    actor_rollout_ref.model.use_remove_padding=True \
    actor_rollout_ref.actor.optim.lr=1e-6 \
    actor_rollout_ref.actor.optim.lr_warmup_steps_ratio=0.285 \
    actor_rollout_ref.actor.use_kl_loss=true \
    actor_rollout_ref.actor.ppo_mini_batch_size=32 \
    actor_rollout_ref.actor.ppo_micro_batch_size=4 \
    actor_rollout_ref.actor.fsdp_config.param_offload=true \
    actor_rollout_ref.actor.fsdp_config.grad_offload=true \
    actor_rollout_ref.actor.fsdp_config.optimizer_offload=true \
    actor_rollout_ref.rollout.log_prob_micro_batch_size=8 \
    actor_rollout_ref.rollout.tensor_model_parallel_size=1 \
    actor_rollout_ref.rollout.name=vllm \
    actor_rollout_ref.rollout.gpu_memory_utilization=0.6 \
    actor_rollout_ref.ref.log_prob_micro_batch_size=8 \
    actor_rollout_ref.ref.fsdp_config.param_offload=True \
    actor_rollout_ref.actor.kl_loss_coef=0.001 \
    actor_rollout_ref.actor.kl_loss_type=low_var_kl \
    algorithm.no_think_rl=false \
    actor_rollout_ref.rollout.n_agent=5 \
    actor_rollout_ref.rollout.n=1 \
    actor_rollout_ref.rollout.temperature=0.7 \
    actor_rollout_ref.actor.state_masking=true \
    trainer.logger=['console'] \
    +trainer.val_only=false \
    +trainer.val_before_train=true \
    trainer.default_hdfs_dir=null \
    trainer.n_gpus_per_node=1 \
    trainer.nnodes=1 \
    trainer.save_freq=10 \
    trainer.test_freq=10 \
    trainer.project_name=$WAND_PROJECT \
    trainer.experiment_name=$EXPERIMENT_NAME \
    trainer.total_epochs=5 \
    trainer.total_training_steps=80 \
    trainer.default_hdfs_dir=null \
    trainer.default_local_dir=verl_checkpoints/$EXPERIMENT_NAME \
    max_turns=8 \
    retriever.url="http://127.0.0.1:8000" \
    retriever.topk=15 \
    reward_model.structure_format_score=0.2 \
    reward_model.final_format_score=0.1 \
    reward_model.retrieval_score=0.1 \
    2>&1 | tee $EXPERIMENT_NAME.log

# Các giá trị batch size đã đổi so với gốc (lệch có chủ ý cho 1 GPU 16GB):
#   data.train_batch_size 256 -> 32 ; data.val_batch_size 1024 -> 128
#   ppo_mini_batch_size 256 -> 32 ; ppo_micro_batch_size 64 -> 4
#   rollout/ref log_prob_micro_batch_size 128 -> 8
#   tensor_model_parallel_size 2 -> 1 ; trainer.n_gpus_per_node 8 -> 1
#   trainer.logger ['wandb'] -> ['console'] (không cần tài khoản W&B; 'console' là
#   logger hợp lệ của veRL này — verl/trainer/config/ppo_trainer.yaml dòng 170:
#   logger: [ 'console', 'wandb' ])
#   retriever.topk 10 -> 15 (theo bài báo, Bug 4b)
# GIỮ NGUYÊN theo bài báo / file gốc: lr 1e-6, warmup 0.285, kl 0.001 low_var_kl,
# temperature 0.7, n_agent 5, max_turns 8, total_training_steps 80, hệ số reward
# 0.2 / 0.1 / 0.1, max_prompt_length 13824, max_response_length 512.
