"""Eval harness: run one config end to end and log the metrics.

Usage:
    python -m src.evaluate --config configs/exp0_baseline.yaml --retrieval-only   # pages only
    python -m src.evaluate --config configs/answers_best.yaml                      # + answers
    python -m src.evaluate --config configs/answers_best.yaml --limit 5            # quick test

Metrics:
  - hit@k (k in evaluate.hit_k): a top-k chunk is from the gold doc AND covers a gold page
  - doc_hit@k: a top-k chunk is from the gold doc (diagnostic: wrong doc vs wrong page)
  - mrr@K: reciprocal rank of the first page hit within top_k
  - all_gold@5: EVERY gold page is in the top 5 (stricter than hit@5, which needs only one).
    Matters for questions whose answer needs several pages (35 of 150). Also reported on just
    those questions: multi_hit@5 (any gold page) vs multi_all_gold@5 (all gold pages).
  - answer_acc (without --retrieval-only): the LLM answers from the top context_k chunks
    (src/generate.py) and is graded against the reference (src/grade.py: numbers in code, text by
    an LLM judge). Also: partially correct, "not found", accuracy when the gold page was / was not
    in the top 5, and by grading method.
  - faithfulness: not yet measured

Every metric is reported on three question sets (see data/splits.json):
  all (150), heldout (129, not inspected while building), debug (21).
95% bootstrap CIs are written to the run's metrics.json.

Writes results/runs/<run_id>/{config.yaml,predictions.jsonl,metrics.json} and appends one row per
question set to results/results.csv.
"""

import argparse
import csv
import json
import random
import subprocess
import time
from pathlib import Path

import yaml
from tqdm import tqdm

from .config import DATA, ROOT, load_config, namespace_for
from .generate import generate
from .grade import grade
from .llm import USAGE, usage_summary
from .index import vector_store
from .retrieve import build_filter, retrieve, search_texts
from .schema import Question, Retrieved

RESULTS = ROOT / "results"
CSV_FIELDS = [
    "run_id", "timestamp", "config", "git_commit", "corpus", "split", "n_questions",
    "hit@1", "hit@3", "hit@5", "hit@10", "doc_hit@5", "mrr@10", "all_gold@5",
    "answer_acc", "faithfulness", "notes",
]


def load_questions() -> list[Question]:
    qs = []
    with open(DATA / "financebench.jsonl") as f:
        for line in f:
            r = json.loads(line)
            qs.append(Question(
                qid=r["financebench_id"], question=r["question"], reference_answer=r["answer"],
                doc_name=r["doc_name"], company=r["company"],
                gold_pages=sorted({e["evidence_page_num"] for e in r["evidence"]}),
                question_type=r["question_type"],
            ))
    return qs


def first_hit_rank(retrieved: list[Retrieved], q: Question, need_page: bool = True) -> int | None:
    for r in retrieved:
        c = r.chunk
        if c.doc_name == q.doc_name and (not need_page or set(c.pages) & set(q.gold_pages)):
            return r.rank
    return None


def all_gold_rank(retrieved: list[dict], doc_name: str, gold_pages: list[int]) -> int | None:
    """Rank by which ALL gold pages have appeared (None if any gold page is not retrieved).
    Works on saved predictions: `retrieved` items have rank, doc_name, pages."""
    ranks = []
    for page in gold_pages:
        found = [r["rank"] for r in retrieved if r["doc_name"] == doc_name and page in r["pages"]]
        if not found:
            return None
        ranks.append(min(found))
    return max(ranks)


def hit_at_k(retrieved: list[Retrieved], q: Question, k: int) -> bool:
    rank = first_hit_rank(retrieved, q)
    return rank is not None and rank <= k


def bootstrap_ci(values: list[float], n: int = 2000, seed: int = 0) -> tuple[float, float]:
    rng = random.Random(seed)
    means = sorted(sum(rng.choices(values, k=len(values))) / len(values) for _ in range(n))
    return means[int(0.025 * n)], means[int(0.975 * n)]


def git_commit() -> str:
    sha = subprocess.run(["git", "rev-parse", "--short", "HEAD"], capture_output=True,
                         text=True, cwd=ROOT).stdout.strip()
    dirty = subprocess.run(["git", "status", "--porcelain", "--", "src", "configs"],
                           capture_output=True, text=True, cwd=ROOT).stdout.strip()
    return f"{sha}{'-dirty' if dirty else ''}"


def summarize(preds: list[dict], ks: list[int], top_k: int) -> dict:
    m = {}
    for k in ks:
        vals = [float(p["page_rank"] is not None and p["page_rank"] <= k) for p in preds]
        m[f"hit@{k}"] = sum(vals) / len(vals)
        m[f"hit@{k}_ci95"] = bootstrap_ci(vals)
    vals = [float(p["doc_rank"] is not None and p["doc_rank"] <= 5) for p in preds]
    m["doc_hit@5"] = sum(vals) / len(vals)
    m[f"mrr@{top_k}"] = sum(1 / p["page_rank"] for p in preds if p["page_rank"]) / len(preds)
    full = lambda p: p["all_gold_rank"] is not None and p["all_gold_rank"] <= 5  # noqa: E731
    m["all_gold@5"] = sum(map(full, preds)) / len(preds)
    multi = [p for p in preds if len(p["gold_pages"]) > 1]
    m["multi_n"] = len(multi)
    if multi:
        m["multi_hit@5"] = sum(p["page_rank"] is not None and p["page_rank"] <= 5
                               for p in multi) / len(multi)
        m["multi_all_gold@5"] = sum(map(full, multi)) / len(multi)
    graded = [p for p in preds if "grade" in p]
    if graded:
        ok = lambda p: p["grade"]["correct"]  # noqa: E731
        hit5 = lambda p: p["page_rank"] is not None and p["page_rank"] <= 5  # noqa: E731
        vals = [float(ok(p)) for p in graded]
        m["answer_acc"] = sum(vals) / len(vals)
        m["answer_acc_ci95"] = bootstrap_ci(vals)
        m["answer_partial"] = sum(p["grade"]["verdict"] == "partially_correct" for p in graded) / len(graded)
        m["answer_not_found"] = sum(p["grade"]["method"] == "not_found" for p in graded) / len(graded)
        for name, sub_ in [("acc_gold_in_top5", [p for p in graded if hit5(p)]),
                           ("acc_gold_not_in_top5", [p for p in graded if not hit5(p)])]:
            m[name] = sum(map(ok, sub_)) / len(sub_) if sub_ else None
            m[name + "_n"] = len(sub_)
        for method in ("numeric", "judge"):
            sub_ = [p for p in graded if p["grade"]["method"] == method]
            m[f"acc_{method}"] = sum(map(ok, sub_)) / len(sub_) if sub_ else None
            m[f"acc_{method}_n"] = len(sub_)
    m["n"] = len(preds)
    return m


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--config", required=True)
    ap.add_argument("--retrieval-only", action="store_true")
    ap.add_argument("--notes", default="")
    ap.add_argument("--limit", type=int, default=None, help="only the first N questions (quick test)")
    args = ap.parse_args()
    answers = not args.retrieval_only

    cfg = load_config(args.config)
    random.seed(cfg["seed"])
    splits = json.loads((DATA / "splits.json").read_text())
    questions = load_questions()[: args.limit]
    references = {json.loads(l)["financebench_id"]: json.loads(l)["answer"]
                  for l in open(DATA / "financebench.jsonl")}
    store = vector_store(cfg)
    top_k, ks = cfg["retrieve"]["top_k"], cfg["evaluate"]["hit_k"]

    suffix = f"_first{args.limit}" if args.limit else ""
    run_id = f"{time.strftime('%Y%m%d-%H%M%S')}_{cfg['name']}_{cfg['ingest']['corpus']}{suffix}"
    run_dir = RESULTS / "runs" / run_id
    run_dir.mkdir(parents=True)
    (run_dir / "config.yaml").write_text(yaml.safe_dump(cfg, sort_keys=False))

    preds = []
    out = open(run_dir / "predictions.jsonl", "w")  # written as we go: a stopped run keeps its progress
    for q in tqdm(questions, desc="retrieve + answer" if answers else "retrieve"):
        retrieved = retrieve(q, store, cfg)
        saved = [{"rank": r.rank, "chunk_id": r.chunk.chunk_id, "score": r.score,
                  "doc_name": r.chunk.doc_name, "pages": r.chunk.pages,
                  **({"detail": r.detail} if r.detail else {})} for r in retrieved]
        preds.append({
            "qid": q.qid, "question_type": q.question_type, "doc_name": q.doc_name,
            "gold_pages": q.gold_pages, "filter": build_filter(q, cfg),
            "query": search_texts(q.question, cfg)["search"][0],
            "search_texts": search_texts(q.question, cfg),
            "page_rank": first_hit_rank(retrieved, q),
            "doc_rank": first_hit_rank(retrieved, q, need_page=False),
            "all_gold_rank": all_gold_rank(saved, q.doc_name, q.gold_pages),
            "retrieved": saved,
        })
        if answers:
            ans = generate(q, retrieved, cfg)
            g = grade(q.question, references[q.qid], ans, cfg["evaluate"]["judge_model"])
            preds[-1].update({
                "answer": ans.answer, "final_value": ans.final_value, "found": ans.found,
                "cited_chunks": ans.cited_chunks, "cited_pages": ans.cited_pages,
                "parse_error": ans.parse_error, "reference": references[q.qid], "grade": g,
            })
        out.write(json.dumps(preds[-1]) + "\n")
        out.flush()
    out.close()

    subsets = {"all": None, "heldout": set(splits["heldout"]), "debug": set(splits["debug"])}
    metrics = {}
    for name, ids in subsets.items():
        sub = [p for p in preds if ids is None or p["qid"] in ids]
        metrics[name] = summarize(sub, ks, top_k)
    metrics["by_question_type"] = {
        t: summarize([p for p in preds if p["question_type"] == t], ks, top_k)
        for t in sorted({p["question_type"] for p in preds})
    }
    metrics["namespace"] = namespace_for(cfg)
    if answers:
        metrics["llm_usage"] = dict(USAGE)
    (run_dir / "metrics.json").write_text(json.dumps(metrics, indent=1))

    csv_path = RESULTS / "results.csv"
    new = not csv_path.exists() or csv_path.stat().st_size == 0
    commit = git_commit()
    # quick test runs (--limit) are not added to the official results table
    with open(csv_path if not args.limit else run_dir / "results_row.csv", "a", newline="") as f:
        w = csv.DictWriter(f, fieldnames=CSV_FIELDS)
        if new:
            w.writeheader()
        for name in subsets:
            m = metrics[name]
            w.writerow({
                "run_id": run_id, "timestamp": time.strftime("%Y-%m-%d %H:%M:%S"),
                "config": Path(args.config).name, "git_commit": commit,
                "corpus": cfg["ingest"]["corpus"], "split": name, "n_questions": m["n"],
                **{f"hit@{k}": round(m[f"hit@{k}"], 4) for k in ks},
                "doc_hit@5": round(m["doc_hit@5"], 4), "mrr@10": round(m[f"mrr@{top_k}"], 4),
                "all_gold@5": round(m["all_gold@5"], 4),
                "answer_acc": round(m["answer_acc"], 4) if "answer_acc" in m else "",
                "faithfulness": "", "notes": args.notes + (f" (first {args.limit})" if args.limit else ""),
            })

    print(f"\nRun {run_id}  (namespace {metrics['namespace']}, git {commit})")
    hdr = "".join(f"{f'hit@{k}':>9}" for k in ks) + f"{'doc_hit@5':>11}{'mrr@10':>9}{'all_gold@5':>12}"
    print(f"{'set':<22}{'n':>4}{hdr}")
    rows = list(subsets) + [f"type:{t}" for t in metrics["by_question_type"]]
    for name in rows:
        m = metrics[name] if name in metrics else metrics["by_question_type"][name[5:]]
        vals = "".join(f"{m[f'hit@{k}']:>9.3f}" for k in ks)
        print(f"{name:<22}{m['n']:>4}{vals}{m['doc_hit@5']:>11.3f}{m[f'mrr@{top_k}']:>9.3f}"
              f"{m['all_gold@5']:>12.3f}")
    a = metrics["all"]
    print(f"\nQuestions needing several pages ({a['multi_n']}): any gold page in top 5 "
          f"{a['multi_hit@5']:.3f}, ALL gold pages in top 5 {a['multi_all_gold@5']:.3f}")
    lo, hi = metrics["all"]["hit@5_ci95"]
    print(f"\nhit@5 (all) 95% CI: [{lo:.3f}, {hi:.3f}]")
    if answers:
        f3 = lambda v: "-" if v is None else f"{v:.3f}"  # noqa: E731
        print(f"\nANSWERS{'':<15}{'n':>4}{'correct':>9}{'partial':>9}{'not found':>11}"
              f"{'gold in top5':>14}{'gold missed':>13}")
        for name in rows:
            m = metrics[name] if name in metrics else metrics["by_question_type"][name[5:]]
            print(f"{name:<22}{m['n']:>4}{m['answer_acc']:>9.3f}{m['answer_partial']:>9.3f}"
                  f"{m['answer_not_found']:>11.3f}{f3(m['acc_gold_in_top5']):>14}"
                  f"{f3(m['acc_gold_not_in_top5']):>13}")
        lo, hi = a["answer_acc_ci95"]
        print(f"\nanswer accuracy (all) 95% CI: [{lo:.3f}, {hi:.3f}] | numeric-graded "
              f"{f3(a['acc_numeric'])} (n={a['acc_numeric_n']}), judge-graded {f3(a['acc_judge'])} "
              f"(n={a['acc_judge_n']})")
        print(f"LLM usage: {usage_summary()}")


if __name__ == "__main__":
    main()
