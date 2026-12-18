# Free-platform limits used in Phase 0 — checked 2026-11-22 (web search, secondary sources)

Google publishes almost none of these numbers as fixed limits; the figures below are what
Google/Kaggle state plus what current guides measured. Re-check at run time (G0/G3 gates).

## Google Colab (free tier)
- GPU: NVIDIA T4, 15–16 GB VRAM, when available — NOT guaranteed; CPU-only during peak demand.
- Session: at most 12 hours; disconnects after ~90 minutes idle; closing the browser ends execution
  (only Pro+ runs up to 24 h in background).
- Weekly GPU quota: NOT published by Google; guides report roughly 15–30 GPU-hours/week, throttled.
- RAM: ~12 GB system RAM. No Docker daemon; no persistent server/API hosting on free tier.
- Sources: https://fastero.com/blog/google-colab-limits (Fastero, 2026-11-06, citing Google's FAQ);
  https://www.spheron.network/blog/google-colab-alternatives-8-gpu-clouds-compared-2026/ ;
  https://dev.to/yakhilesh/google-colab-free-gpus-in-your-browser-81m (T4 15.8 GB).
- Verdict for this project: OK for TKG Tier A (200-question eval, batched, checkpoint results to
  Drive) and for week-5 KGC mini-runs, IF each run fits in one 12 h session. NOT usable for the
  PersonalAI Docker stack (no Docker daemon) and NOT for any always-on service.

## Kaggle Notebooks (free tier)
- GPU (current, since 15 Sep 2026): GPU T4 x2 — two NVIDIA T4, 16 GB each. THE P100 IS RETIRED
  (15 Sep 2026); a notebook asking for P100 now runs on T4 x2. Correction to the task brief,
  which still listed "P100 16 GB, 9 h sessions": the 9 h figure is the TPU session length.
- Quota: ~30 GPU-hours/week (shared P100/T4x2 pool), resets Saturday 00:00 UTC; ~20 TPU-hours/week.
- Session: at most 12 hours per GPU run (TPU 9 h); interactive idle timeout ~40 min unless using
  "Save & Run All (Commit)" batch mode (runs up to the 12 h cap, tab can be closed).
- Requirements: phone-verified Kaggle account unlocks GPU + internet. 2 concurrent sessions max.
  Internet must be ON to pip-install / download models. Check remaining quota with `kaggle quota`.
- Sources: https://fastero.com/blog/kaggle-gpu (Fastero, checked 2026-11-20 — "P100 retired
  15 Sep 2026; T4 x2 the only free GPU"); https://dev.to/viswaretas_kotra/how-can-you-get-free-cloud-gpus-for-ai-training-522f
  (limits checked 2026-11-14: P100/T4x2, 30 h/week, 12 h/session, 9 h TPU);
  https://github.com/jakubzitko/voidface/blob/HEAD/Documentation/training/kaggle-p100.md
  (30 h/week rolling, 12 h session cap, 3×~10 h sessions per week max).
- Verdict for this project: BEST free option for TKG Tier B (mini GRPO) — 30 h/week is a real,
  published, recurring quota, and batch-commit mode survives closing the tab. T4 x2 (2×16 GB)
  beats Colab's single T4 for vLLM + training. Still: one run must fit in 12 h and the weekly
  30 h budget must cover Tier A + Tier B + week 5 combined, or be spread over 2 weeks.

## Ollama — Qwen2.5:7b (for the PENDING local-machine option)
- `ollama pull qwen2.5:7b` = 4.7 GB download (Q4_K_M, default tag = instruct model).
  Memory: ~5.7 GB at 8K context, ~7.0 GB at 32K context; fits an 8 GB GPU; 16 GB RAM suggested.
- Sources: https://localaimaster.com/models/qwen-2-5-7b (updated 2026-11-02);
  https://www.typingmind.com/self-hosted-ai/ollama/qwen2.5 (qwen2.5:7b 4.7 GB, 16 GB RAM);
  https://toolkitbox.net/en/articles/local-llm-vps-memory (model data checked 2026-11-06).
- Note: this only covers the LLM. The PersonalAI stack's databases (Neo4j, Qdrant, MongoDB,
  Redis, OpenSearch) are separate; the compose file reserves 100 GB RAM for the full stack,
  so the local machine CANNOT run the full compose — a minimal subset must be defined in P0.
  Which subset fits depends on the machine's RAM — PENDING, see phase0-readiness.md §C.
