"""Dung quy dao nhieu luot TKG tu MULTITQ train + corpus local (CPU, TF-IDF).

Khac quy dao tang B cu (1 luot search_time): moi quy dao co 2 luot tim kiem,
luot 2 dung cong cu theo rang buoc thoi gian cua qtype, du 5 cong cu:
search_time, search_specific, search_before, search_after, search_between.
Thoi gian neo luot 2: uu tien ngay ghi trong cau hoi; neu khong co, dung
thoi gian tai lieu chua dap an vang (oracle anchor, ghi ro trong bao cao).
Chi giu quy dao khi observation luot 2 chua dap an vang.
"""
import json, math, random, re, sys
from collections import Counter, defaultdict
from datetime import date, timedelta

CORPUS = sys.argv[1]
TRAIN = sys.argv[2]
OUT = sys.argv[3]
QUOTA = {q: 200 for q in
         ["equal", "before_after", "first_last", "after_first",
          "before_last", "equal_multi"]}
OBS_DOCS = 5
STOP = set("who whom what when which where did does do was were is are the a an "
            "of to in on at for with by from after before first last same".split())
MONTHS = {m: i + 1 for i, m in enumerate(
    ["january", "february", "march", "april", "may", "june", "july",
     "august", "september", "october", "november", "december"])}
MONTHS.update({m[:3]: v for m, v in list(MONTHS.items())})

def toks(s):
    return [t for t in re.split(r"[^a-z0-9]+", s.lower()) if t and t not in STOP]

docs, times = [], []
for line in open(CORPUS):
    d = json.loads(line)
    docs.append(d["contents"]); times.append(d["time"])
print("corpus", len(docs), flush=True)
postings = defaultdict(list); df = Counter()
doc_toks = []
for i, c in enumerate(docs):
    ts = set(toks(c.replace("_", " ")))
    doc_toks.append(ts)
    for t in ts:
        postings[t].append(i); df[t] += 1
N = len(docs)
idf = {t: math.log(1 + N / (1 + c)) for t, c in df.items()}

def retrieve(query, mode="time", t1=None, t2=None, topk=15):
    scores = defaultdict(float)
    for t in set(toks(query)):
        w = idf.get(t, 0.0)
        if not w:
            continue
        for i in postings.get(t, ()):
            tm = times[i]
            if mode == "specific" and not tm.startswith(t1):
                continue
            if mode == "before" and not tm < t1:
                continue
            if mode == "after" and not tm > t1:
                continue
            if mode == "between" and not (t1 <= tm <= t2):
                continue
            scores[i] += w
    best = sorted(scores.items(), key=lambda kv: -kv[1])[:topk]
    return [(docs[i], times[i]) for i, _ in best]

def norm(s):
    return re.sub(r"[^a-z0-9]+", " ", str(s).lower().replace("_", " ")).strip()

def contains_gold(texts, gold, doc_times):
    for txt, tm in zip(texts, doc_times):
        nt = norm(txt)
        for g in gold:
            if re.fullmatch(r"\d{4}(-\d{2}(-\d{2})?)?", str(g)):
                if tm.startswith(str(g)):
                    return True
            elif norm(g) and norm(g) in nt:
                return True
    return False

def parse_dates(q):
    out = []
    for d, m, y in re.findall(r"(\d{1,2}) ([A-Za-z]{3,9})\.? (\d{4})", q):
        if m.lower() in MONTHS:
            out.append(f"{y}-{MONTHS[m.lower()]:02d}-{int(d):02d}")
    for m, y in re.findall(r"([A-Za-z]{3,9})\.? (\d{4})", q):
        if m.lower() in MONTHS:
            out.append(f"{y}-{MONTHS[m.lower()]:02d}")
    for y in re.findall(r"\b(19|20)\d{2}\b", q):
        pass
    for y in re.findall(r"\b((?:19|20)\d{2})\b", q):
        if not any(x.startswith(y) for x in out):
            out.append(y)
    return out

def shift(t, days):
    if len(t) == 10:
        return (date.fromisoformat(t) + timedelta(days=days)).isoformat()
    return t

def second_tool(rec, gold_time):
    """Tra (tool, mode, t1, t2, anchor_source)."""
    q, qt = rec["question"], rec["qtype"]
    dates = parse_dates(q)
    if qt in ("equal", "equal_multi"):
        t = dates[0] if dates else gold_time[:len(gold_time)]
        if rec["time_level"] == "year":
            t = t[:4]
        elif rec["time_level"] == "month":
            t = t[:7]
        return "search_specific", "specific", t, None, "question" if dates else "oracle"
    if qt == "before_after":
        if len(dates) >= 2:
            a, b = sorted(dates[:2])
            return "search_between", "between", a, b, "question"
        if dates:
            if re.search(r"\bafter\b", q.lower()):
                return "search_after", "after", dates[0], None, "question"
            return "search_before", "before", dates[0], None, "question"
        return ("search_between", "between", shift(gold_time, -365),
                shift(gold_time, 365), "oracle")
    if qt == "after_first":
        return "search_after", "after", shift(gold_time, -1), None, "oracle"
    if qt == "before_last":
        return "search_before", "before", shift(gold_time, 1), None, "oracle"
    # first_last
    if re.search(r"\blast\b", q.lower()):
        return "search_before", "before", shift(gold_time, 1), None, "oracle"
    return "search_after", "after", shift(gold_time, -1), None, "oracle"

def build(rec):
    gold = [str(a) for a in rec["answers"]]
    docs1 = retrieve(rec["question"], "time")
    if not docs1:
        return None
    gold_time = None
    for txt, tm in docs1:
        if contains_gold([txt], gold, [tm]):
            gold_time = tm; break
    if gold_time is None:
        # tim tai lieu chua dap an vang trong corpus qua token dap an
        if rec["answer_type"] == "entity":
            cand = retrieve(rec["question"] + " " + gold[0], "time")
            for txt, tm in cand:
                if contains_gold([txt], gold, [tm]):
                    gold_time = tm; break
        elif re.fullmatch(r"\d{4}-\d{2}-\d{2}", gold[0]):
            gold_time = gold[0]
    if gold_time is None:
        return None
    tool, mode, t1, t2, anchor = second_tool(rec, gold_time)
    docs2 = retrieve(rec["question"], mode, t1, t2)
    if not docs2 or not contains_gold([d[0] for d in docs2],
                                      gold, [d[1] for d in docs2]):
        return None
    obs1 = "\n".join(f"[{i}] {d[0]}" for i, d in enumerate(docs1[:OBS_DOCS]))
    obs2 = "\n".join(f"[{i}] {d[0]}" for i, d in enumerate(docs2[:OBS_DOCS]))
    args = f'("{rec["question"]}", "{t1}")' if t2 is None else \
           f'("{rec["question"]}", "{t1}", "{t2}")'
    assistant = (
        f"<think>Question type is {rec['qtype']}, time granularity "
        f"{rec['time_level']}. I will search broadly first, then narrow "
        f"with the temporal constraint.</think>\n"
        f"<plan>Step 1: search_time for events related to the question. "
        f"Step 2: use {tool} to enforce the {rec['qtype']} constraint. "
        f"Step 3: answer concisely from the matching evidence.</plan>\n"
        f'<search_time>("{rec["question"]}")</search_time>\n'
        f"<observation>\n{obs1}\n</observation>\n"
        f"<think>The first search gives candidate events. Now I narrow "
        f"the time range with {tool} to check the temporal constraint."
        f"</think>\n"
        f"<{tool}>{args}</{tool}>\n"
        f"<observation>\n{obs2}\n</observation>\n"
        f"<think>The narrowed evidence contains an event matching the "
        f"question and its temporal constraint. The answer is "
        f"{gold[0]}.</think>\n"
        f"<answer> {gold[0]} </answer>")
    return {"quid": rec["quid"], "qtype": rec["qtype"],
            "time_level": rec["time_level"],
            "answer_type": rec["answer_type"], "question": rec["question"],
            "answers": gold, "tools": ["search_time", tool],
            "anchor_source": anchor, "assistant": assistant}

train = json.load(open(TRAIN))
rng = random.Random(123)
by_q = defaultdict(list)
for r in train:
    by_q[r["qtype"]].append(r)
trajs, kept, tried = [], Counter(), Counter()
for q, quota in QUOTA.items():
    pool = by_q[q][:]; rng.shuffle(pool)
    for rec in pool:
        if kept[q] >= quota:
            break
        tried[q] += 1
        t = build(rec)
        if t:
            trajs.append(t); kept[q] += 1
    print(q, "kept", kept[q], "tried", tried[q], flush=True)
rng.shuffle(trajs)
with open(OUT, "w") as f:
    for t in trajs:
        f.write(json.dumps(t, ensure_ascii=False) + "\n")
print("total", len(trajs), dict(kept))
print("tools", Counter(tuple(t["tools"]) for t in trajs))
print("anchor", Counter(t["anchor_source"] for t in trajs))
print("chars mean", sum(len(t["assistant"]) for t in trajs) / len(trajs))
