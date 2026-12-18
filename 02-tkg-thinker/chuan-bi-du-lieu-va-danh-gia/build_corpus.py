#!/usr/bin/env python3
"""Build corpus_full.jsonl for TKG-Thinker retrieval from MultiTQ KG facts.

Original script written for T0 (Dec 2026). NOT copied from any repo file.

Input : a directory with train.txt / valid.txt / test.txt, each line one
        tab-separated temporal quadruple:  lhs<TAB>rel<TAB>rhs<TAB>timestamp
        (the layout of the MultiTQ KG files inside data/Dataset.zip from
        github.com/czy1999/MultiTQ — see T0-fixes.md / verification note).
Output: corpus_full.jsonl, one JSON object per line:
        {"id": <int>, "contents": "<lhs> <rel> <rhs> at <YYYY-MM-DD>",
         "time": "<YYYY-MM-DD>"}

Why this exact shape (verified 2026-11-22 by reading the repo code as text):
- retriever/index_builder.py load_corpus() loads the file with
  datasets.load_dataset('json') and encode_all() embeds the 'contents'
  field (prefixing "passage: " for e5). The file MUST be JSONL with a
  'contents' string per row.
- retriever/tkg_retriever_sever.py extract_date_from_doc() prefers a
  'time' field, else a YYYY-MM-DD regex on 'contents'. Its time index
  (_build_time_index + _find_first_ge/_find_first_gt) uses BINARY SEARCH,
  so the corpus MUST be sorted by time ascending — otherwise the
  before/after/between/specific filters return wrong rows.
- llm_agent/llm_agent/generation_tkg.py _extract_timestamp_from_contents()
  looks for r'\\bat\\s+(\\d{4}...)' in 'contents', so each fact text must
  contain the literal words "at YYYY-MM-DD" for the agent to print the
  "(Time: ...)" label in mode='time'. Rendering as "<lhs> <rel> <rhs> at
  <date>" satisfies both the server regex and the agent regex.

Usage:
    python3 build_corpus.py --kg-dir <dir-with-train-valid-test.txt> \
        --out corpus_full.jsonl
"""
import argparse
import hashlib
import json
import os
import sys
from datetime import datetime

EXPECTED_FILES = ["train.txt", "valid.txt", "test.txt"]


def parse_args():
    p = argparse.ArgumentParser(description="Build corpus_full.jsonl from MultiTQ KG txt files")
    p.add_argument("--kg-dir", required=True,
                   help="Directory containing train.txt / valid.txt / test.txt")
    p.add_argument("--out", required=True, help="Output corpus_full.jsonl path")
    return p.parse_args()


def main():
    args = parse_args()
    seen = set()
    stats = {"input_lines": 0, "malformed": 0, "bad_date": 0, "duplicates": 0}
    rows = []  # (time, lhs, rel, rhs)

    for fname in EXPECTED_FILES:
        path = os.path.join(args.kg_dir, fname)
        if not os.path.isfile(path):
            print(f"WARNING: missing {path} — skipping (expected one of {EXPECTED_FILES})",
                  file=sys.stderr)
            stats.setdefault("missing_files", []).append(fname)
            continue
        with open(path, encoding="utf-8") as f:
            for line in f:
                line = line.rstrip("\n")
                if not line.strip():
                    continue
                stats["input_lines"] += 1
                parts = line.split("\t")
                if len(parts) != 4:
                    stats["malformed"] += 1
                    continue
                lhs, rel, rhs, ts = (x.strip() for x in parts)
                try:
                    datetime.strptime(ts, "%Y-%m-%d")
                except ValueError:
                    stats["bad_date"] += 1
                    continue
                key = (lhs, rel, rhs, ts)
                if key in seen:
                    stats["duplicates"] += 1
                    continue
                seen.add(key)
                rows.append((ts, lhs, rel, rhs))

    rows.sort(key=lambda r: (r[0], r[1], r[2], r[3]))

    out_dir = os.path.dirname(os.path.abspath(args.out))
    os.makedirs(out_dir, exist_ok=True)
    sha = hashlib.sha256()
    with open(args.out, "w", encoding="utf-8") as f:
        for i, (ts, lhs, rel, rhs) in enumerate(rows):
            obj = {"id": i,
                   "contents": f"{lhs} {rel} {rhs} at {ts}",
                   "time": ts}
            text = json.dumps(obj, ensure_ascii=False)
            f.write(text + "\n")
            sha.update((text + "\n").encode("utf-8"))

    stats["output_lines"] = len(rows)
    stats["output_bytes"] = os.path.getsize(args.out)
    stats["output_sha256"] = sha.hexdigest()
    stats["first_time"] = rows[0][0] if rows else None
    stats["last_time"] = rows[-1][0] if rows else None
    stats_path = args.out + ".stats.json"
    with open(stats_path, "w", encoding="utf-8") as f:
        json.dump(stats, f, indent=2, ensure_ascii=False)

    print(json.dumps(stats, indent=2, ensure_ascii=False))
    print(f"Wrote {args.out} + {stats_path}")


if __name__ == "__main__":
    main()
