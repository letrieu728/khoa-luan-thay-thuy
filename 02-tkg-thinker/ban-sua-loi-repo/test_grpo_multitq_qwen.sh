#!/bin/bash
# test_grpo_multitq_qwen.sh — DRAFT ĐÃ SỬA cho T0 (TKG-Thinker, gói miễn phí)
#
# Gốc: tkg-repo/scripts/test_grpo_multitq_qwen.sh (HEAD dde197c).
# Sửa Bug 5 (placeholder rỗng) + chuyển sang 1 GPU + logger console như train script.
# Chi tiết từng sửa chữa + trích dẫn dòng gốc: xem T0-fixes.md.
#
# ĐIỀU KIỆN CHẠY TRƯỚC:
#   - Đã chạy xong Tier B (train script đã sửa) và có checkpoint thật. Giá trị
#     BASE_MODEL dưới đây trỏ tới thư mục checkpoint mặc định của train script đã sửa;
#     ĐIỀN LẠI Ở T0 nếu checkpoint nằm chỗ khác.
#   - Retriever đang chạy ở http://127.0.0.1:8000 (retrieval_launch.sh đã sửa).
#   - Đã có data/multitq/test.parquet (chuyển từ test.json đã tải về
#     prep-2026-11-22/multitq/).
#
# LƯU Ý: file gốc đặt trainer.total_training_steps=400 trong một lần chạy val_only=true
# (dòng 78 gốc) — giá trị này GIỮ NGUYÊN ở đây nhưng rất đáng ngờ: ở chế độ val_only,
# total_training_steps có thể không có tác dụng. T0 kiểm chứng khi chạy thử.

PROJECT_ROOT=/path/to/tkg-thinker

export DATA_DIR="$PROJECT_ROOT/data/multitq"

WAND_PROJECT='Multitq-TKG'

# SỬA (gói miễn phí, 1 GPU): giới hạn đúng 1 GPU, đặt trước khối echo để log in đúng
# GPU dùng (gốc không đặt biến này + n_gpus_per_node=8).
export CUDA_VISIBLE_DEVICES=0

echo "========== TKGQA GRPO TESTING LAUNCHED =========="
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

# SỬA (Bug 5a): gốc dòng 25 là "$PROJECT_ROOT/verl_checkpoints/" (một thư mục, không
# phải checkpoint). Điền đường dẫn checkpoint GRPO thật sau Tier B; giá trị dưới đây
# khớp trainer.default_local_dir của train script đã sửa.
# ---> ĐIỀN LẠI Ở T0 nếu checkpoint nằm ở đường dẫn khác.
export BASE_MODEL="$PROJECT_ROOT/verl_checkpoints/tkg-grpo-qwen2.5-7b-instruct"
# SỬA (Bug 5b): gốc dòng 26 là '' (rỗng; file log sẽ thành ".log"). Đặt tên experiment
# riêng cho lần đánh giá để không ghi đè log/checkpoint của lần train.
export EXPERIMENT_NAME='tkg-grpo-qwen2.5-7b-instruct-eval'

# (CUDA_VISIBLE_DEVICES=0 đã đặt ở trên, trước khối echo.)

export VLLM_ATTENTION_BACKEND=XFORMERS

PYTHONUNBUFFERED=1 python3 -m verl.trainer.main_ppo_tkg \
    data.train_files=$DATA_DIR/train.parquet \
    data.val_files=$DATA_DIR/test.parquet \
    data.train_data_num=null \
    data.val_data_num=null \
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
    actor_rollout_ref.rollout.temperature=0.01 \
    actor_rollout_ref.actor.state_masking=true \
    trainer.logger=['console'] \
    +trainer.val_only=true \
    +trainer.val_before_train=true \
    trainer.default_hdfs_dir=null \
    trainer.n_gpus_per_node=1 \
    trainer.nnodes=1 \
    trainer.save_freq=10 \
    trainer.test_freq=20 \
    trainer.project_name=$WAND_PROJECT \
    trainer.experiment_name=$EXPERIMENT_NAME \
    trainer.total_epochs=5 \
    trainer.total_training_steps=400 \
    trainer.default_hdfs_dir=null \
    trainer.default_local_dir=verl_checkpoints/$EXPERIMENT_NAME \
    max_turns=8 \
    retriever.url="http://127.0.0.1:8000" \
    retriever.topk=15 \
    reward_model.structure_format_score=0 \
    reward_model.final_format_score=0 \
    reward_model.retrieval_score=0 \
    2>&1 | tee $EXPERIMENT_NAME.log

# Các giá trị đã đổi so với gốc (lệch có chủ ý cho 1 GPU 16GB / sửa placeholder):
#   BASE_MODEL: thư mục verl_checkpoints/ -> checkpoint GRPO thật (xem trên)
#   EXPERIMENT_NAME: '' -> 'tkg-grpo-qwen2.5-7b-instruct-eval'
#   data.train_batch_size 256 -> 32 ; data.val_batch_size 1024 -> 128
#   ppo_mini_batch_size 256 -> 32 ; ppo_micro_batch_size 64 -> 4
#   rollout/ref log_prob_micro_batch_size 128 -> 8
#   tensor_model_parallel_size 2 -> 1 ; trainer.n_gpus_per_node 8 -> 1
#   trainer.logger ['wandb'] -> ['console'] (xem ghi chú ở train script đã sửa)
# GIỮ NGUYÊN theo file gốc (đúng cho eval): retriever.topk=15, reward 0/0/0,
# temperature 0.01, val_only=true, total_training_steps=400 (đáng ngờ, xem trên).
