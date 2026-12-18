#!/usr/bin/env python3
"""Chay thu nhe chan doan truy hoi tren HotpotQA da chuan bi san.

KHONG phai tai hien PersonalAI 2.0: khong do thi tri thuc, khong LLM,
khong lap ke hoach. Chi do TF-IDF truy hoi context (don luot vs 2 buoc
mo rong truy van bang tieu de context buoc 1) de co so that ve do kho
truy hoi 2-hop o quy mo P1 (20 cau) va P2 (100 cau) truoc khi dung stack.
Chi dung thu vien chuan, chay CPU, RAM thap.
"""
import ast, csv, json, math, re, resource, time
from collections import Counter, defaultdict
from pathlib import Path

BASE = Path.home() / "workspace/goals/graduation-thesis-supervisor-search/hidden_files/prep-2026-11-22"
OUT = Path(__file__).resolve().parent
STOP = set("the a an of in on at to for and or is are was were be been what who whom which when where why how did do does is it its as by with from that this these those he she they his her their".split())
TOK = re.compile(r"[a-z0-9]+")

def tokens(text):
    return [t for t in TOK.findall(text.lower()) if t not in STOP and len(t) > 1]

def load():
    with open(BASE / "hotpotqa_qa_pairs.csv", newline="", encoding="utf-8") as f:
        qa = list(csv.DictReader(f))
    for r in qa:
        r["qa_idx"] = int(r["qa_idx"])
    with open(BASE / "hotpotqa-full/relevant_contexts.csv", newline="", encoding="utf-8") as f:
        ctx = list(csv.DictReader(f))
    for i, c in enumerate(ctx):
        c["doc_id"] = i
        c["qa_idxes"] = ast.literal_eval(c["qa_idxes"])
    return qa, ctx

class Tfidf:
    def __init__(self, docs, title_weight=3):
        self.docs = docs
        self.title_weight = title_weight
        df = Counter()
        self.tf = []
        for d in docs:
            c = Counter(tokens(d["context"]))
            for t in tokens(d["title"]):
                c[t] += title_weight
            self.tf.append(c)
            for t in c:
                df[t] += 1
        n = len(docs)
        self.idf = {t: math.log((n + 1) / (v + 1)) + 1.0 for t, v in df.items()}
        self.vec = []
        self.norm = []
        self.postings = defaultdict(list)
        for i, c in enumerate(self.tf):
            v = {t: (1 + math.log(k)) * self.idf[t] for t, k in c.items()}
            self.vec.append(v)
            self.norm.append(math.sqrt(sum(x * x for x in v.values())) or 1.0)
            for t in v:
                self.postings[t].append(i)

    def search(self, query_tokens, topk, exclude=()):
        q = Counter(query_tokens)
        qv = {t: (1 + math.log(k)) * self.idf.get(t, 0.0) for t, k in q.items() if t in self.idf}
        qn = math.sqrt(sum(x * x for x in qv.values())) or 1.0
        scores = defaultdict(float)
        for t, w in qv.items():
            for i in self.postings[t]:
                if i in exclude:
                    continue
                scores[i] += w * self.vec[i][t] / (qn * self.norm[i])
        ranked = sorted(scores.items(), key=lambda kv: -kv[1])
        return [(self.docs[i]["doc_id"], round(s, 4)) for i, s in ranked[:topk]]

def norm_text(s):
    return " ".join(TOK.findall(s.lower()))

def evaluate(name, questions, pool_docs, gold_map):
    t0 = time.time()
    index = Tfidf(pool_docs)
    by_id = {d["doc_id"]: d for d in pool_docs}
    methods = ["single", "iter2"]
    agg = {m: Counter() for m in methods}
    traces = []
    for q in questions:
        gold = gold_map[q["qa_idx"]]
        qt = tokens(q["question"])
        single = [d for d, _ in index.search(qt, 10)]
        # 2 buoc: buoc 1 lay top1, buoc 2 mo rong truy van bang tieu de buoc 1
        hop1 = single[:1]
        exp = qt + tokens(by_id[hop1[0]]["title"]) * 2 if hop1 else qt
        hop2 = [d for d, _ in index.search(exp, 9, exclude=set(hop1))]
        iter2 = hop1 + hop2
        ans = norm_text(q["answer"])
        for m, ranked in (("single", single), ("iter2", iter2)):
            a = agg[m]
            a["n"] += 1
            for k in (2, 5, 10):
                hit = len(set(ranked[:k]) & gold)
                a[f"recall@{k}"] += hit / len(gold)
                a[f"both@{k}"] += 1 if hit == len(gold) else 0
                a[f"any@{k}"] += 1 if hit > 0 else 0
            for rank, d in enumerate(ranked, 1):
                if d in gold:
                    a["mrr"] += 1.0 / rank
                    break
            if ans not in ("yes", "no"):
                a["ans_n"] += 1
                for k in (2, 5):
                    joined = " ".join(norm_text(by_id[d]["context"]) for d in ranked[:k])
                    a[f"ans_in_top{k}"] += 1 if ans in joined else 0
        traces.append({
            "qa_idx": q["qa_idx"], "question": q["question"], "answer": q["answer"],
            "gold_titles": [by_id[d]["title"] for d in sorted(gold)],
            "single_top5": [by_id[d]["title"] for d in single[:5]],
            "iter2_top5": [by_id[d]["title"] for d in iter2[:5]],
            "single_both@2": len(set(single[:2]) & gold) == len(gold),
            "iter2_both@2": len(set(iter2[:2]) & gold) == len(gold),
        })
    result = {"pool": name, "n_questions": len(questions), "n_docs": len(pool_docs),
              "seconds": round(time.time() - t0, 2), "methods": {}}
    for m in methods:
        a = agg[m]; n = a["n"]
        result["methods"][m] = {
            **{f"recall@{k}": round(a[f"recall@{k}"] / n, 4) for k in (2, 5, 10)},
            **{f"both@{k}": round(a[f"both@{k}"] / n, 4) for k in (2, 5, 10)},
            **{f"any@{k}": round(a[f"any@{k}"] / n, 4) for k in (2, 5, 10)},
            "mrr_first_gold": round(a["mrr"] / n, 4),
            "answer_in_top2_rate_non_yesno": round(a["ans_in_top2"] / a["ans_n"], 4) if a["ans_n"] else None,
            "answer_in_top5_rate_non_yesno": round(a["ans_in_top5"] / a["ans_n"], 4) if a["ans_n"] else None,
            "n_non_yesno": a["ans_n"],
        }
    return result, traces

def main():
    t0 = time.time()
    qa, ctx = load()
    gold_map = defaultdict(set)
    for c in ctx:
        for qi in c["qa_idxes"]:
            gold_map[qi].add(c["doc_id"])
    out = {"note": "Chan doan TF-IDF, khong phai tai hien PersonalAI 2.0 (khong KG, khong LLM, khong planning).",
           "data": {"qa_pairs": len(qa), "contexts": len(ctx)}, "runs": []}
    all_traces = {}
    for label, nq, full in (("P1_20cau_pool40", 20, False),
                            ("P2_100cau_pool200", 100, False),
                            ("P2_100cau_pool3933", 100, True)):
        qs = qa[:nq]
        if full:
            pool = ctx
        else:
            ids = set()
            for q in qs:
                ids |= gold_map[q["qa_idx"]]
            pool = [c for c in ctx if c["doc_id"] in ids]
        # gold_map dung doc_id toan cuc; pool giu nguyen doc_id nen khop
        res, traces = evaluate(label, qs, pool, gold_map)
        out["runs"].append(res)
        all_traces[label] = traces
        print(label, json.dumps(res, ensure_ascii=False))
    # phan tich loi P2 pool day du: 10 cau single khong du ca 2 gold o top2
    fails = [t for t in all_traces["P2_100cau_pool3933"] if not t["single_both@2"]]
    out["error_analysis_P2_fullpool"] = {
        "single_fail_both@2": len(fails), "of": 100,
        "iter2_rescued_both@2": sum(1 for t in fails if t["iter2_both@2"]),
        "examples_10": fails[:10],
    }
    out["total_seconds"] = round(time.time() - t0, 2)
    out["peak_rss_mb"] = round(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1024, 1)
    (OUT / "ket-qua-chay-thu-nhe.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    (OUT / "trace-chay-thu-nhe.json").write_text(json.dumps(all_traces, ensure_ascii=False, indent=1), encoding="utf-8")
    print("total_seconds", out["total_seconds"], "peak_rss_mb", out["peak_rss_mb"])
    print("error_analysis", out["error_analysis_P2_fullpool"]["single_fail_both@2"],
          "iter2_rescued", out["error_analysis_P2_fullpool"]["iter2_rescued_both@2"])

if __name__ == "__main__":
    main()
