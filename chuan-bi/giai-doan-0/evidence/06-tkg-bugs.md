# TKG-Thinker — re-verification of the 5 known repo defects, 2026-11-22 (HEAD dde197c)

All quotes are verbatim from files in prep-2026-11-22/tkg-repo (read-only inspection).

## Bug 1 — CONFIRMED: retrieval_launch.sh calls a non-existent file
- scripts/retrieval_launch.sh: `python "$PROJECT_ROOT/retriever/tkg_retriever.py" \`
- retriever/ contains exactly: index_builder.py, tkg_retriever_sever.py
- There is NO tkg_retriever.py. The real file is spelled "sever" (typo for "server").
- Fix: change the launch script to tkg_retriever_sever.py (or rename the file).

## Bug 2 — CONFIRMED: index/corpus path mismatch between build and launch scripts (bge vs e5)
- scripts/build_index_bge.sh: corpus=$PROJECT_ROOT/data/multitq/corpus_full.jsonl ;
  save_dir=$PROJECT_ROOT/data/multitq/index_full/bge ; retriever bge-m3
  (CUDA_VISIBLE_DEVICES=0,1,2,3,4,5,6,7 — hardcodes 8 GPUs)
- scripts/retrieval_launch.sh: INDEX_DIR=$PROJECT_ROOT/data/multitq/index_full/e5 ;
  index_file=$INDEX_DIR/e5_Flat.index ; corpus_file=$PROJECT_ROOT/data/multitq/index_full/corpus_full.jsonl ;
  retriever_name=e5 ; retriever_path=$PROJECT_ROOT/model/e5-base-v2 ; --topk 15 --faiss_gpu
- Mismatches: index dir bge vs e5; corpus path data/multitq/corpus_full.jsonl (build)
  vs data/multitq/index_full/corpus_full.jsonl (launch).
- The launch script's arguments (--index_path, --corpus_path, --topk, --retriever_model,
  --faiss_gpu) DO match the argparse of tkg_retriever_sever.py (topk default 10, overridden
  to 15 by the launch script). The retriever hardcodes retrieval_method="e5" and
  pooling "mean" in its __main__ Config.

## Bug 3 — CONFIRMED: no e5 index-build script
- scripts/ contains exactly: build_index_bge.sh, retrieval_launch.sh,
  test_grpo_multitq_qwen.sh, train_grpo_tkg.sh. No build_index_e5.sh.
- Mitigation is easy: retriever/index_builder.py accepts --retrieval_method and its
  MODEL2POOLING map includes "e5": "mean". A build_index_e5.sh can be written by copying
  build_index_bge.sh and changing retriever_name/model/save_dir (and corpus path to match
  the launch script). Note index_builder.py sets HF_HUB_OFFLINE=1 / TRANSFORMERS_OFFLINE=1
  and loads the model with local_files_only=True — the e5 model must already be downloaded
  locally (e.g. into $PROJECT_ROOT/model/e5-base-v2).

## Bug 4 — CONFIRMED: train script deviates from the paper
- scripts/train_grpo_tkg.sh: BASE_MODEL='Qwen/Qwen2.5-7B' (BASE model; the paper trains
  Qwen2.5-7B-Instruct) ; retriever.topk=10 (paper: 15) ; trainer.n_gpus_per_node=8 ;
  trainer.total_training_steps=80 ; data.train_batch_size=256.
- Reward coefficients in the train script match the paper: structure_format_score=0.2,
  final_format_score=0.1, retrieval_score=0.1.
- Additional note: train script uses wandb logging (trainer.logger=['wandb']) — needs a
  W&B account/network; on free platforms set logger to console or disable.

## Bug 5 — CONFIRMED: test script has empty placeholders
- scripts/test_grpo_multitq_qwen.sh: BASE_MODEL="$PROJECT_ROOT/verl_checkpoints/" (a directory,
  not a checkpoint) ; EXPERIMENT_NAME='' (empty) ; the log file would be ".log"
  (tee $EXPERIMENT_NAME.log). trainer.total_training_steps=400 in a val_only=true run.
- The test script DOES use retriever.topk=15 (correct) and reward scores 0 (correct for eval).
- Fix: fill BASE_MODEL with the actual checkpoint path and EXPERIMENT_NAME with a name.

## Other findings (same files)
- README.md: no MULTITQ download URL, no data-preparation instructions, no LICENSE,
  no requirements.txt. Step 4 points SFT trajectory construction to the external repo
  OPPO-PersonalAI/Agent_Foundation_Models (not inspected in Phase 0).
- Environment (README Step 1): conda python=3.10; pip install torch transformers datasets
  faiss-gpu fastapi uvicorn pydantic ray hydra-core omegaconf tqdm numpy — ALL UNPINNED.
- veRL is vendored: verl/version/version contains "0.1". No upstream veRL version pin
  recorded anywhere in the repo (see evidence/11-verl-version.txt).
- tkg_retriever_sever.py: model .cuda() call — the retriever service REQUIRES a GPU.
  With --faiss_gpu it also needs faiss-gpu. On a T4 this is fine; on CPU-only it is not.
