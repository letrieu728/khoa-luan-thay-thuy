"""Phan tich cap ba moc tang A / SFT / GRPO tu du lieu tung cau.

Dung khi da co eval200_raw.jsonl (chan doan SFT) va eval200_grpo_raw.jsonl
(GRPO) tai tu Kaggle Output. Khong co file thi chi in bang tang A va
khoang p McNemar suy tu bien 94/200 va 100/200, khong bia so cap.
"""
import collections, json, math, os, sys
from math import comb

def wilson(k, n, z=1.959964):
    p = k / n; d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return [round(c - h, 4), round(c + h, 4)]

def mcnemar_exact(b, c):
    n = b + c
    if n == 0:
        return 1.0
    k = min(b, c)
    return min(1.0, 2 * sum(comb(n, i) for i in range(k + 1)) / 2 ** n)

def hit(pred, gold):
    if not pred:
        return 0
    p = str(pred).lower().strip()
    return int(any(str(g).lower() in p for g in gold))

def load_raw(path):
    out = {}
    for line in open(path):
        r = json.loads(line)
        out[r["quid"]] = {"qtype": r["qtype"], "pred": r.get("pred"),
                          "hit": hit(r.get("pred"), r["gold"]),
                          "answered": int(bool(r.get("pred"))),
                          "n_search": r.get("n_search", 0)}
    return out

def by_qtype(data):
    c = collections.defaultdict(lambda: [0, 0, 0])
    for v in data.values():
        c[v["qtype"]][0] += v["hit"]; c[v["qtype"]][1] += 1
        c[v["qtype"]][2] += v["answered"]
    return {q: {"hits": h, "n": n, "hits_at_1": round(h / n, 4),
                "answered": a} for q, (h, n, a) in sorted(c.items())}

def paired(a, b):
    quids = sorted(set(a) & set(b))
    both = sum(a[q]["hit"] and b[q]["hit"] for q in quids)
    a_only = sum(a[q]["hit"] and not b[q]["hit"] for q in quids)
    b_only = sum(b[q]["hit"] and not a[q]["hit"] for q in quids)
    neither = len(quids) - both - a_only - b_only
    return {"n": len(quids), "both_hit": both, "a_only": a_only,
            "b_only": b_only, "neither": neither,
            "mcnemar_exact_p": mcnemar_exact(a_only, b_only)}

if __name__ == "__main__":
    here = os.path.dirname(os.path.abspath(__file__))
    tier_a = {}
    for line in open(os.path.join(
            here, "..", "ket-qua-tier-a", "tier-a-results", "results.jsonl")):
        r = json.loads(line)
        tier_a[r["quid"]] = {"qtype": r["qtype"], "pred": r["predicted_answer"],
                             "hit": r["hit_subset"],
                             "answered": int(r["status"] == "answered"),
                             "n_search": r["n_search"]}
    result = {"tier_a": {"hits": sum(v["hit"] for v in tier_a.values()),
                         "n": len(tier_a),
                         "wilson95": wilson(54, 200),
                         "by_qtype": by_qtype(tier_a)}}
    sft_path = sys.argv[1] if len(sys.argv) > 1 else None
    grpo_path = sys.argv[2] if len(sys.argv) > 2 else None
    if sft_path and grpo_path and os.path.exists(sft_path) \
            and os.path.exists(grpo_path):
        sft, grpo = load_raw(sft_path), load_raw(grpo_path)
        for name, data in [("sft", sft), ("grpo", grpo)]:
            h = sum(v["hit"] for v in data.values())
            result[name] = {"hits": h, "n": len(data),
                            "wilson95": wilson(h, len(data)),
                            "by_qtype": by_qtype(data)}
        result["paired_sft_grpo"] = paired(sft, grpo)
        result["paired_tier_a_sft"] = paired(tier_a, sft)
        result["paired_tier_a_grpo"] = paired(tier_a, grpo)
    else:
        result["sft"] = {"hits": 94, "n": 200, "wilson95": wilson(94, 200),
                         "by_qtype": None,
                         "note": "eval200_raw.jsonl chi co tren Kaggle Output "
                                 "tkg-tier-b-diagnostic, chua tai ve repo"}
        result["grpo"] = {"hits": 100, "n": 200,
                          "wilson95": wilson(100, 200), "by_qtype": None,
                          "note": "eval200_grpo_raw.jsonl chi co tren Kaggle "
                                  "Output tkg-tier-b-grpo, chua tai ve repo"}
        ps = [mcnemar_exact(100 - x, 94 - x) for x in range(0, 95)]
        result["paired_sft_grpo"] = {
            "status": "chua tinh duoc, thieu du lieu tung cau",
            "mcnemar_p_range_from_margins": [round(min(ps), 4),
                                             round(max(ps), 4)]}
    print(json.dumps(result, ensure_ascii=False, indent=2))
