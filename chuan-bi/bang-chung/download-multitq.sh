#!/bin/bash
# Download MULTITQ train/dev/test.json from HuggingFace chenziyang/MultiTQ.
# Expected sizes (HF API, evidence/07-multitq-hf-tree.json, 22/11/2026):
#   train.json 136586564 byte ; dev.json 20317458 byte ; test.json 19266816 byte
# Retry policy (per task): one retry per file; if still failing, stop and record.
set -u
BASE="https://huggingface.co/datasets/chenziyang/MultiTQ/resolve/main"
OUT="$HOME/workspace/goals/graduation-thesis-supervisor-search/hidden_files/prep-2026-11-22/multitq"
LOG="$HOME/workspace/goals/graduation-thesis-supervisor-search/hidden_files/prep-2026-11-22/week1-prep/evidence/multitq-download.log"
mkdir -p "$OUT"
exec > >(tee -a "$LOG") 2>&1
echo "=== MULTITQ download started: $(date -u '+%Y-%m-%d %H:%M:%S UTC') ==="
overall=0
for f in train.json dev.json test.json; do
  echo "--- $f ---"
  ok=0
  for attempt in 1 2; do
    echo "attempt $attempt: curl -fL $BASE/$f"
    if curl -fL --connect-timeout 30 -o "$OUT/$f" "$BASE/$f"; then ok=1; break; fi
    echo "attempt $attempt FAILED (exit $?)"
    sleep 10
  done
  if [ "$ok" -eq 0 ]; then
    echo "RESULT $f: FAILED after 2 attempts"
    overall=1
  else
    echo "RESULT $f: downloaded, size $(stat -c%s "$OUT/$f") byte"
  fi
done
echo "=== verification ==="
python3 - <<'PYEOF'
import hashlib, os
base = os.path.expanduser("~/workspace/goals/graduation-thesis-supervisor-search/hidden_files/prep-2026-11-22/multitq")
expected = {"train.json": 136586564, "dev.json": 20317458, "test.json": 19266816}
lines = []
for name, exp in expected.items():
    p = os.path.join(base, name)
    if not os.path.exists(p):
        print(f"{name}: MISSING")
        lines.append(f"{name}: MISSING")
        continue
    size = os.path.getsize(p)
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    status = "OK" if size == exp else f"SIZE MISMATCH (expected {exp})"
    print(f"{name}: {size} byte, sha256 {h.hexdigest()} [{status}]")
    lines.append(f"{name}  {size}  {h.hexdigest()}  {status}")
with open(os.path.join(os.path.dirname(base), "week1-prep", "evidence", "multitq-hashes.txt"), "w") as f:
    f.write("\n".join(lines) + "\n")
PYEOF
echo "overall exit: $overall"
echo "=== MULTITQ download finished: $(date -u '+%Y-%m-%d %H:%M:%S UTC') ==="
exit $overall
