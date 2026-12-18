"""Gan tracking vao lan chay that PersonalAI 2.0 (P1/P2/P3).

Nguyen tac: bieu do chi sinh tu metric log trong luc chay that tren
Weights & Biases / MLflow / TensorBoard. Module nay khong ve bieu do,
khong tao so lieu. Backend nao khong co khoa/truy cap thi bo qua va
luon ghi JSONL cuc bo de doi chieu.

Cach dung trong notebook:
    from run_tracker import RunTracker
    tracker = RunTracker(project="personalai-2.0", run_name="P1-kaggle",
                         config={"commit": "82bf3ac", "phase": "P1", "n_docs": 20})
    tracker.log(step=i, metrics={"memorize/docs_done": n,
                                 "memorize/docs_per_min": rate})
    tracker.log(step=j, metrics={"qa/latency_s": dt, "qa/em": em})
    tracker.finish(summary={"qa/em_rate": 0.0})
"""
import json
import os
import time


class RunTracker:
    def __init__(self, project, run_name, config=None, local_path="tracking-log.jsonl"):
        self.project = project
        self.run_name = run_name
        self.config = config or {}
        self.local_path = local_path
        self.backends = []
        self._wandb = None
        self._mlflow = None
        self._tb = None
        self._t0 = time.time()
        self._step_counter = 0

        # Weights & Biases: chi khi co WANDB_API_KEY trong moi truong
        # (dat qua Kaggle Secrets / Colab Secrets, khong ghi khoa vao notebook).
        if os.environ.get("WANDB_API_KEY"):
            try:
                import wandb
                self._wandb = wandb.init(project=project, name=run_name,
                                         config=self.config, reinit=True)
                self.backends.append("wandb")
                print("Tracking: Weights & Biases -", self._wandb.url)
            except Exception as e:
                print("Tracking: W&B khong khoi tao duoc:", str(e)[:200])

        # MLflow: chi khi co MLFLOW_TRACKING_URI (server tu dung hoac local).
        if os.environ.get("MLFLOW_TRACKING_URI"):
            try:
                import mlflow
                mlflow.set_tracking_uri(os.environ["MLFLOW_TRACKING_URI"])
                mlflow.set_experiment(project)
                mlflow.start_run(run_name=run_name)
                if self.config:
                    mlflow.log_params({k: str(v)[:250] for k, v in self.config.items()})
                self._mlflow = mlflow
                self.backends.append("mlflow")
                print("Tracking: MLflow -", os.environ["MLFLOW_TRACKING_URI"])
            except Exception as e:
                print("Tracking: MLflow khong khoi tao duoc:", str(e)[:200])

        # TensorBoard: ghi event file cuc bo, mo bang `tensorboard --logdir runs`.
        try:
            from torch.utils.tensorboard import SummaryWriter
            self._tb = SummaryWriter(log_dir=os.path.join("runs", run_name))
            self.backends.append("tensorboard")
            print("Tracking: TensorBoard - runs/" + run_name)
        except Exception:
            pass

        self._write_local({"event": "init", "project": project, "run_name": run_name,
                           "config": self.config, "backends": self.backends})
        if not self.backends:
            print("Tracking: chua co backend web (thieu WANDB_API_KEY/MLFLOW_TRACKING_URI), "
                  "chi ghi JSONL cuc bo:", local_path)

    def _write_local(self, rec):
        rec = dict(rec)
        rec["elapsed_s"] = round(time.time() - self._t0, 1)
        with open(self.local_path, "a", encoding="utf-8") as f:
            f.write(json.dumps(rec, ensure_ascii=False) + "\n")

    def log(self, step, metrics):
        """Log metric cua buoc chay that. metrics: dict ten -> so."""
        clean = {k: float(v) for k, v in metrics.items() if v is not None}
        self._step_counter += 1
        step = self._step_counter  # step don dieu, tranh W&B rot lich su QA
        self._write_local({"event": "log", "step": step, "metrics": clean})
        if self._wandb is not None:
            self._wandb.log(clean, step=step)
        if self._mlflow is not None:
            self._mlflow.log_metrics(clean, step=step)
        if self._tb is not None:
            for k, v in clean.items():
                self._tb.add_scalar(k, v, step)

    def log_qa(self, idx, latency_s, em, contains_gold=None, llm_calls=None):
        """Log mot cau QA kem trung binh tich luy, de W&B tu sinh duong cong
        chat luong va do tre theo thu tu cau nhu form bao cao bai bao."""
        if not hasattr(self, "_qa"):
            self._qa = []
        self._qa.append((latency_s, em))
        n = len(self._qa)
        metrics = {
            "qa/latency_s": latency_s,
            "qa/em": em,
            "qa/em_cum": sum(e for _, e in self._qa) / n,
            "qa/latency_mean_cum": sum(l for l, _ in self._qa) / n,
            "qa/n_done": n,
        }
        if contains_gold is not None:
            metrics["qa/contains_gold"] = contains_gold
        if llm_calls is not None:
            metrics["qa/llm_calls"] = llm_calls
        self.log(step=idx, metrics=metrics)

    def log_system(self, step):
        """RAM/VRAM hien tai (do that tu he thong, khong uoc luong)."""
        metrics = {}
        try:
            with open("/proc/meminfo", encoding="utf-8") as f:
                info = dict(line.split(":", 1) for line in f if ":" in line)
            total = int(info["MemTotal"].split()[0]) / 1048576
            avail = int(info["MemAvailable"].split()[0]) / 1048576
            metrics["system/ram_used_gb"] = round(total - avail, 2)
            metrics["system/ram_total_gb"] = round(total, 2)
        except Exception:
            pass
        try:
            import subprocess
            out = subprocess.run(
                ["nvidia-smi", "--query-gpu=memory.used", "--format=csv,noheader,nounits"],
                capture_output=True, text=True, timeout=10).stdout.strip()
            if out:
                metrics["system/vram_used_gb"] = round(int(out.splitlines()[0]) / 1024, 2)
        except Exception:
            pass
        if metrics:
            self.log(step=step, metrics=metrics)
        return metrics

    def finish(self, summary=None):
        summary = summary or {}
        self._write_local({"event": "finish", "summary": summary})
        if self._wandb is not None:
            for k, v in summary.items():
                self._wandb.summary[k] = v
            self._wandb.finish()
        if self._mlflow is not None:
            if summary:
                self._mlflow.log_metrics({k: float(v) for k, v in summary.items()
                                          if isinstance(v, (int, float))})
            self._mlflow.end_run()
        if self._tb is not None:
            self._tb.close()
        print("Tracking: da dong run", self.run_name, "- backend:", self.backends or ["jsonl"])
