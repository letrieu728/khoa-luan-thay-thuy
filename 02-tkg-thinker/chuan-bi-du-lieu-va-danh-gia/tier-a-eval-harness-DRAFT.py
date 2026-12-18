#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Tier A eval harness — BẢN NHÁP (DRAFT), CHƯA TỪNG CHẠY.
Đánh giá mô hình nền Qwen2.5-7B-Instruct (chưa huấn luyện) trên 200 câu MULTITQ
theo đúng vòng lặp agent của TKG-Thinker, để đo điểm xuất phát trước Tier B.

CĂN CỨ DUY NHẤT (đọc text, không chạy code repo):
  1. tkg-repo/instruction.txt — vòng lặp think -> plan -> search -> observation
     -> ... -> answer; 9 hàm: think, plan, search_specific, search_before,
     search_after, search_between, search_time, observation, answer.
  2. tkg-repo/retriever/tkg_retriever_sever.py — API retriever:
     POST /retrieve_time_batch, port 8000; request {queries, modes, t1_list,
     t2_list, topk, return_scores}; response {"result": [[{"document":
     {"id", "contents"}, "index", "score"}]]}; mode: "specific" | "before" |
     "after" | "between" | "time".
  3. multitq/test.json — 54.584 câu; mỗi bản ghi: quid, question, answers
     (list), answer_type (entity|time), time_level (day|month|year),
     qtype (equal|before_after|first_last|after_first|before_last|equal_multi),
     qlabel (Single|Multiple).

TRẠNG THÁI: DRAFT. Chưa chạy (cần GPU + model + index e5 đã build + retriever
server đang chạy). T0 PHẢI kiểm chứng 8 giả định A1–A8 bên dưới với
llm_agent/generation_tkg.py (file này KHÔNG đọc trong phiên viết draft) rồi
mới chạy; mọi chỗ ghi GIẢ ĐỊNH đều chưa chắc đúng.

GIẢ ĐỊNH CẦN KIỂM CHỨNG Ở T0:
  A1. Cách ghép prompt: draft ghép instruction.txt + "\\n\\nQuestion: <câu hỏi>\\n"
      rồi nối tiếp text model sinh ra và các khối <observation>. Agent gốc có
      thể dùng chat template / system prompt khác — đối chiếu generation_tkg.py.
  A2. Backend gọi LLM: draft dùng transformers AutoModelForCausalLM +
      AutoTokenizer (greedy, do_sample=False), tham số --model-path trỏ tới
      Qwen2.5-7B-Instruct. Agent gốc có thể dùng vLLM hoặc cách khác — đối
      chiếu generation_tkg.py; nếu khác thì thay hàm generate() cho khớp.
  A3. Định dạng <observation>: draft ghi mỗi doc một dòng
      "[<index>] <contents>" (kèm score nếu return_scores). Agent gốc có thể
      ghi khác (ví dụ chỉ contents, hoặc kèm time) — đối chiếu generation_tkg.py.
  A4. Parse lệnh search: draft dùng regex bắt thẻ <search_xxx>("query", "t")
      hoặc ("query", "t1", "t2") ở lần sinh cuối; nếu model sinh nhiều thẻ thì
      lấy thẻ CUỐI cùng; nếu không parse được thì dừng câu đó với status
      "parse_fail". Cần kiểm chứng cách agent gốc parse (có thể nó lấy thẻ
      ĐẦU tiên, hoặc chỉ chấp nhận đúng 1 thẻ mỗi lượt).
  A5. Chuẩn hóa đáp án cho Hits@1: draft chuẩn hóa bằng strip + lowercase +
      gộp khoảng trắng, rồi so sánh chuỗi chính xác với từng đáp án gold.
      Chưa chắc agent/bài báo chuẩn hóa như vậy (ví dụ có thể giữ nguyên
      case, hoặc chuẩn hóa entity khác).
  A6. qlabel Multiple (gold có nhiều đáp án): draft tính HIT nếu đáp án dự
      đoán khớp BẤT KỲ đáp án nào trong list gold. Chưa chắc đây là cách
      tính Hits@1 của bài báo cho câu nhiều đáp án — kiểm chứng ở T0.
  A7. Đáp án loại time: draft so sánh chuỗi trực tiếp (ví dụ "2010").
      Nếu model trả "2010-01-01" trong khi gold là "2010" (hoặc ngược lại)
      thì tính MISS; có thể cần chuẩn hóa theo time_level (day/month/year)
      — quyết ở T0.
  A8. Giới hạn vòng lặp: draft dùng tối đa 8 lượt search / câu (B_max=8
      theo bài báo) và max_new_tokens 512 mỗi lượt sinh; temperature 0.0
      (greedy, theo bài báo §inference). Nếu model không ra <answer> sau
      8 lượt thì status "no_answer".

CÁCH CHẠY (ở T0, trên máy có GPU, sau khi đã kiểm chứng A1–A8):
  1. Khởi động retriever: bash scripts/retrieval_launch.sh  (cổng 8000,
     topk mặc định 15 theo script đã sửa).
  2. Kiểm tra: curl http://localhost:8000/health  -> {"status": "ok"}.
  3. Chạy harness:
       python3 tier-a-eval-harness-DRAFT.py \
         --model-path /path/to/Qwen2.5-7B-Instruct \
         --retriever-url http://localhost:8000 \
         --test-json /path/to/multitq/test.json \
         --instruction /path/to/tkg-repo/instruction.txt \
         --out-dir ./tier-a-results --n 200 --seed 42 --topk 15
  4. Kết quả: tier-a-results/results.jsonl (1 dòng / câu), traces.jsonl
     (5 trace mẫu đầy đủ), summary.json (Hits@1 tổng + theo qtype /
     answer_type / time_level + số lượt search trung bình).

ĐỘ LỆCH ĐÃ GHI RÕ SO VỚI BÀI BÁO (đánh giá mô hình nền, không phải tái hiện):
  - Tier A là EVALUATION-ONLY của mô hình nền chưa huấn luyện, KHÔNG phải
    tái hiện TKG-Thinker (bài báo dùng SFT+GRPO). Không được ghi "tái hiện
    TKG-Thinker" từ kết quả này.
  - Chỉ 200/54.584 câu test (mẫu phân tầng theo qtype), không phải toàn bộ
    test set.
"""

import argparse
import json
import random
import re
import sys
from collections import Counter, defaultdict

# ---------------------------------------------------------------------------
# Cấu hình lấy từ bài báo / repo (đã kiểm chứng bằng đọc text)
# ---------------------------------------------------------------------------
# Ánh xạ hàm search trong instruction.txt -> mode của API retriever
# (mode là chuỗi mà tkg_retriever_sever.py time_range_indices() chấp nhận).
SEARCH_TO_MODE = {
    "search_specific": "specific",
    "search_before": "before",
    "search_after": "after",
    "search_between": "between",
    "search_time": "time",
}

# Mẫu 200 câu phân tầng theo qtype — tỉ lệ đúng test.json (54.584 câu):
#   equal 17311 (31,72%) -> 63 | before_after 11073 (20,29%) -> 41
#   first_last 10480 (19,20%) -> 38 | after_first 6266 (11,48%) -> 23
#   before_last 6247 (11,45%) -> 23 | equal_multi 3207 (5,88%) -> 12
#   Tổng: 63+41+38+23+23+12 = 200.
STRATUM_200 = {
    "equal": 63,
    "before_after": 41,
    "first_last": 38,
    "after_first": 23,
    "before_last": 23,
    "equal_multi": 12,
}

# Regex bắt thẻ search do model sinh ra. Dạng theo instruction.txt:
#   <search_specific>("query", "t")</search_specific>
#   <search_between>("query", "t1", "t2")</search_between>
#   <search_time>("query")</search_time>
SEARCH_RE = re.compile(
    r"<(search_specific|search_before|search_after|search_between|search_time)>"
    r"\s*\(\s*(.*?)\s*\)\s*</\1>",
    re.DOTALL,
)
ARG_RE = re.compile(r'"([^"]*)"|\'([^\']*)\'')
ANSWER_RE = re.compile(r"<answer>\s*(.*?)\s*</answer>", re.DOTALL)


# ---------------------------------------------------------------------------
# Tiện ích
# ---------------------------------------------------------------------------
def normalize_answer(s):
    """GIẢ ĐỊNH A5: chuẩn hóa đáp án để so sánh exact match.
    strip + lowercase + gộp khoảng trắng. T0 kiểm chứng lại."""
    return " ".join(str(s).strip().lower().split())


def parse_search_call(text):
    """GIẢ ĐỊNH A4: lấy thẻ search CUỐI cùng trong text vừa sinh.
    Trả về (func_name, [args]) hoặc None nếu không parse được."""
    matches = list(SEARCH_RE.finditer(text))
    if not matches:
        return None
    m = matches[-1]
    func = m.group(1)
    raw_args = m.group(2)
    args = [a if a is not None else b
            for a, b in ARG_RE.findall(raw_args)]
    return func, args


def format_observation(docs):
    """GIẢ ĐỊNH A3: định dạng khối <observation> đưa lại cho model.
    Mỗi doc một dòng: [<index>] <contents>. T0 kiểm chứng lại."""
    if not docs:
        return "<observation>\nNo relevant events found.\n</observation>"
    lines = ["<observation>"]
    for d in docs:
        doc = d.get("document", {})
        lines.append(f"[{d.get('index')}] {doc.get('contents', '')}")
    lines.append("</observation>")
    return "\n".join(lines)


# ---------------------------------------------------------------------------
# Backend gọi LLM — GIẢ ĐỊNH A2 (thay được bằng vLLM nếu agent gốc dùng vLLM)
# ---------------------------------------------------------------------------
class TransformersBackend:
    """Gọi Qwen2.5-7B-Instruct bằng transformers, greedy decoding.
    GIẢ ĐỊNH A2: chưa kiểm chứng agent gốc dùng backend nào."""

    def __init__(self, model_path, max_new_tokens=512):
        from transformers import AutoModelForCausalLM, AutoTokenizer
        import torch
        self.tokenizer = AutoTokenizer.from_pretrained(
            model_path, trust_remote_code=False, local_files_only=True)
        self.model = AutoModelForCausalLM.from_pretrained(
            model_path, torch_dtype=torch.bfloat16,
            device_map="auto", trust_remote_code=False,
            local_files_only=True)
        self.model.eval()
        self.max_new_tokens = max_new_tokens

    def generate(self, prompt):
        inputs = self.tokenizer(prompt, return_tensors="pt").to(
            self.model.device)
        out = self.model.generate(
            **inputs, max_new_tokens=self.max_new_tokens,
            do_sample=False,  # GIẢ ĐỊNH A8: temperature 0.0 (greedy)
            pad_token_id=self.tokenizer.eos_token_id)
        text = self.tokenizer.decode(
            out[0][inputs["input_ids"].shape[1]:],
            skip_special_tokens=True)
        return text


# ---------------------------------------------------------------------------
# Retriever client — theo đúng API tkg_retriever_sever.py
# ---------------------------------------------------------------------------
class RetrieverClient:
    def __init__(self, base_url, topk=15, timeout=120):
        import requests
        self.requests = requests
        self.base_url = base_url.rstrip("/")
        self.topk = topk
        self.timeout = timeout

    def health(self):
        r = self.requests.get(f"{self.base_url}/health",
                              timeout=10)
        return r.status_code == 200 and r.json().get("status") == "ok"

    def retrieve(self, query, mode, t1=None, t2=None):
        """Một lượt search -> list docs (mỗi doc: {"document": {...},
        "index": int, "score": float})."""
        payload = {
            "queries": [query],
            "modes": [mode],
            "t1_list": [t1],
            "t2_list": [t2],
            "topk": self.topk,
            "return_scores": True,
        }
        r = self.requests.post(
            f"{self.base_url}/retrieve_time_batch",
            json=payload, timeout=self.timeout)
        r.raise_for_status()
        result = r.json().get("result", [[]])
        return result[0] if result else []


# ---------------------------------------------------------------------------
# Vòng lặp agent cho 1 câu hỏi — theo instruction.txt
# ---------------------------------------------------------------------------
def run_one_question(question, instruction, llm, retriever,
                     max_turns=8):
    """Chạy vòng lặp think -> plan -> [search -> observation -> think]* ->
    answer. Trả về dict kết quả + trace đầy đủ."""
    # GIẢ ĐỊNH A1: ghép prompt = instruction + câu hỏi. T0 kiểm chứng lại
    # cách agent gốc ghép (chat template / system prompt).
    prompt = instruction.rstrip() + f"\n\nQuestion: {question}\n"
    trace = [{"role": "prompt", "text": prompt}]
    n_search = 0
    status = "no_answer"
    predicted = None

    for _ in range(max_turns + 1):
        gen = llm.generate(prompt)
        trace.append({"role": "model", "text": gen})
        prompt += gen

        ans = ANSWER_RE.search(gen)
        if ans:
            predicted = ans.group(1).strip()
            status = "answered"
            break

        call = parse_search_call(gen)
        if call is None:
            status = "parse_fail"
            break
        func, args = call
        mode = SEARCH_TO_MODE[func]
        # search_time chỉ có 1 đối số (query); các hàm khác có query + t(s).
        if func == "search_time":
            if len(args) < 1:
                status = "parse_fail"
                break
            query, t1, t2 = args[0], None, None
        elif func == "search_between":
            if len(args) < 3:
                status = "parse_fail"
                break
            query, t1, t2 = args[0], args[1], args[2]
        else:
            if len(args) < 2:
                status = "parse_fail"
                break
            query, t1, t2 = args[0], args[1], None

        try:
            docs = retriever.retrieve(query, mode, t1, t2)
        except Exception as e:  # noqa: BLE001 — ghi lỗi vào trace, không crash
            trace.append({"role": "error", "text": repr(e)})
            status = "retriever_error"
            break
        n_search += 1
        obs = format_observation(docs)
        trace.append({"role": "observation", "text": obs,
                      "n_docs": len(docs)})
        prompt += "\n" + obs + "\n"
        if n_search >= max_turns:
            status = "max_turns"
            break

    return {"predicted": predicted, "status": status,
            "n_search": n_search, "trace": trace}


# ---------------------------------------------------------------------------
# Lấy mẫu + chấm điểm
# ---------------------------------------------------------------------------
def stratified_sample(records, strata, seed=42):
    """Lấy mẫu phân tầng theo qtype, deterministic theo seed.
    records: list bản ghi test.json. strata: {qtype: số câu}."""
    rng = random.Random(seed)
    by_qtype = defaultdict(list)
    for r in records:
        by_qtype[r.get("qtype")].append(r)
    sample = []
    for qtype, n in strata.items():
        pool = by_qtype.get(qtype, [])
        if len(pool) < n:
            raise ValueError(
                f"qtype {qtype}: chỉ có {len(pool)} câu, cần {n}")
        sample.extend(rng.sample(pool, n))
    rng.shuffle(sample)
    return sample


def score_hit(predicted, gold_answers):
    """GIẢ ĐỊNH A5/A6/A7: HIT nếu đáp án chuẩn hóa khớp BẤT KỲ gold nào.
    Chưa kiểm chứng cách tính Hits@1 của bài báo cho câu Multiple/time."""
    if predicted is None:
        return 0
    p = normalize_answer(predicted)
    return int(any(p == normalize_answer(g) for g in gold_answers))


def main():
    ap = argparse.ArgumentParser(
        description="Tier A eval harness (DRAFT) — Qwen2.5-7B-Instruct "
                    "trên 200 câu MULTITQ.")
    ap.add_argument("--model-path", required=True,
                    help="Đường dẫn tới Qwen2.5-7B-Instruct (local).")
    ap.add_argument("--retriever-url", default="http://localhost:8000",
                    help="Base URL của retriever server (mặc định :8000).")
    ap.add_argument("--test-json", required=True)
    ap.add_argument("--instruction", required=True,
                    help="Đường dẫn tới instruction.txt của repo.")
    ap.add_argument("--out-dir", required=True)
    ap.add_argument("--n", type=int, default=200,
                    help="Số câu đánh giá (mặc định 200, phân tầng).")
    ap.add_argument("--seed", type=int, default=42)
    ap.add_argument("--topk", type=int, default=15,
                    help="Số evidence mỗi lượt search (bài báo: 15).")
    ap.add_argument("--max-turns", type=int, default=8,
                    help="Số lượt search tối đa / câu (B_max=8).")
    ap.add_argument("--max-new-tokens", type=int, default=512)
    args = ap.parse_args()

    import os
    os.makedirs(args.out_dir, exist_ok=True)

    with open(args.test_json, encoding="utf-8") as f:
        records = json.load(f)
    with open(args.instruction, encoding="utf-8") as f:
        instruction = f.read()

    if args.n == 200:
        sample = stratified_sample(records, STRATUM_200, seed=args.seed)
    else:
        rng = random.Random(args.seed)
        sample = rng.sample(records, args.n)

    retriever = RetrieverClient(args.retriever_url, topk=args.topk)
    if not retriever.health():
        print(f"LỖI: retriever không phản hồi tại {args.retriever_url}/health",
              file=sys.stderr)
        print("Khởi động retriever trước: bash scripts/retrieval_launch.sh",
              file=sys.stderr)
        sys.exit(2)
    llm = TransformersBackend(args.model_path,
                              max_new_tokens=args.max_new_tokens)

    results_path = os.path.join(args.out_dir, "results.jsonl")
    traces_path = os.path.join(args.out_dir, "traces.jsonl")
    n_trace_saved = 0
    hits = 0
    per_qtype = defaultdict(lambda: [0, 0])      # qtype -> [hit, total]
    per_atype = defaultdict(lambda: [0, 0])      # answer_type -> [hit, total]
    per_tlevel = defaultdict(lambda: [0, 0])     # time_level -> [hit, total]
    status_counter = Counter()
    total_search = 0

    with open(results_path, "w", encoding="utf-8") as rf, \
            open(traces_path, "w", encoding="utf-8") as tf:
        for i, rec in enumerate(sample):
            out = run_one_question(
                rec["question"], instruction, llm, retriever,
                max_turns=args.max_turns)
            hit = score_hit(out["predicted"], rec["answers"])
            hits += hit
            total_search += out["n_search"]
            per_qtype[rec["qtype"]][0] += hit
            per_qtype[rec["qtype"]][1] += 1
            per_atype[rec["answer_type"]][0] += hit
            per_atype[rec["answer_type"]][1] += 1
            per_tlevel[rec["time_level"]][0] += hit
            per_tlevel[rec["time_level"]][1] += 1
            status_counter[out["status"]] += 1
            rf.write(json.dumps({
                "quid": rec["quid"], "qtype": rec["qtype"],
                "time_level": rec["time_level"],
                "answer_type": rec["answer_type"],
                "qlabel": rec["qlabel"], "question": rec["question"],
                "gold_answers": rec["answers"],
                "predicted_answer": out["predicted"],
                "hit": hit, "status": out["status"],
                "n_search": out["n_search"],
            }, ensure_ascii=False) + "\n")
            # Lưu 5 trace mẫu đầu tiên (đầy đủ từng lượt).
            if n_trace_saved < 5:
                tf.write(json.dumps({
                    "quid": rec["quid"], "question": rec["question"],
                    "gold_answers": rec["answers"],
                    "predicted_answer": out["predicted"],
                    "hit": hit, "trace": out["trace"],
                }, ensure_ascii=False) + "\n")
                n_trace_saved += 1
            if (i + 1) % 20 == 0:
                print(f"[{i + 1}/{len(sample)}] Hits@1 tạm: "
                      f"{hits / (i + 1):.4f}")

    n = len(sample)
    summary = {
        "n": n,
        "hits_at_1_overall": hits / n if n else 0.0,
        "hits": hits,
        "per_qtype": {k: {"hit": v[0], "total": v[1],
                          "hits_at_1": v[0] / v[1] if v[1] else 0.0}
                      for k, v in sorted(per_qtype.items())},
        "per_answer_type": {k: {"hit": v[0], "total": v[1],
                                "hits_at_1": v[0] / v[1] if v[1] else 0.0}
                            for k, v in sorted(per_atype.items())},
        "per_time_level": {k: {"hit": v[0], "total": v[1],
                               "hits_at_1": v[0] / v[1] if v[1] else 0.0}
                           for k, v in sorted(per_tlevel.items())},
        "status_counts": dict(status_counter),
        "mean_search_calls": total_search / n if n else 0.0,
        "assumptions": "A1-A8 chưa kiểm chứng (xem đầu file); "
                       "Tier A là evaluation-only của mô hình nền, "
                       "KHÔNG phải tái hiện TKG-Thinker.",
    }
    with open(os.path.join(args.out_dir, "summary.json"),
              "w", encoding="utf-8") as f:
        json.dump(summary, f, ensure_ascii=False, indent=2)
    print(json.dumps(summary, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
