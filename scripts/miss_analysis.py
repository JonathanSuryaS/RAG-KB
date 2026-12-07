"""Where do the gold pages end up, and is the answer in the top 5 anyway?

Runs a config's search with a LONGER list (top 100 pages instead of 10) and reports, for all 150
questions (counts only for held-out questions; details only for practice questions):

  a) where the gold page ended up:
       rank 1-5        hit
       rank 6-10       just missed
       rank 11-100     found but ranked low
       not in top 100  search barely sees it
     plus: wrong report in the top 5, and multi-page questions with only some pages found

  b) strict vs lenient hit@5 (the gold label can be stricter than it should be: the answer often
     appears on several pages, but only one is marked gold):
       strict   the gold page is in the top 5
       lenient  strict, OR a top-5 chunk from the same company contains the answer's number
     Only answers with a number >= 100 that is not a percentage are checked (e.g. "$1577.00"):
     smaller numbers and percentages match too often by coincidence, and calculated answers
     (ratios) usually appear on no page at all. A number is matched in the chunk text with
     thousands separators removed, also at x1000 / /1000 (reports in thousands vs millions).
     This is a signal, not proof: the number could be in the wrong column or context.

Usage:
    python scripts/miss_analysis.py --config configs/exp4_rerank_fused.yaml
"""

import argparse
import copy
import json
import re
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from src.config import load_config  # noqa: E402
from src.evaluate import load_questions  # noqa: E402
from src.index import vector_store  # noqa: E402
from src.retrieve import retrieve  # noqa: E402

_NUM = re.compile(r"(?<![\w.])\(?-?\$?\s?(\d{1,3}(?:,\d{3})+|\d+)(\.\d+)?(?![\w])")
_YEARLIKE = re.compile(r"^(19|20)\d{2}$")


def numbers(text: str) -> set[float]:
    out = set()
    for whole, frac in _NUM.findall(text):
        out.add(float(whole.replace(",", "") + (frac or "")))
    return out


def answer_values(answer: str) -> list[float]:
    """Numbers >= 100 in the reference answer, excluding percentages and year-like numbers."""
    vals = []
    for m in re.finditer(r"\$?\s?(\d{1,3}(?:,\d{3})+|\d+)(\.\d+)?\s*(%|percent)?", answer):
        whole, frac, pct = m.group(1), m.group(2) or "", m.group(3)
        if pct or (_YEARLIKE.match(whole) and not frac):
            continue
        v = float(whole.replace(",", "") + frac)
        if v >= 100:
            vals.append(v)
    return vals


def value_in(text: str, value: float) -> bool:
    found = numbers(text)
    return any(abs(f - v) <= 0.5 for f in found for v in (value, value * 1000, value / 1000))


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--config", required=True)
    args = ap.parse_args()
    cfg = load_config(args.config)
    deep = copy.deepcopy(cfg)
    deep["retrieve"]["top_k"] = 100
    store = vector_store(cfg)
    debug = set(json.load(open(ROOT / "data/splits.json"))["debug"])
    answers = {json.loads(l)["financebench_id"]: json.loads(l)["answer"]
               for l in open(ROOT / "data/financebench.jsonl")}

    buckets, by_type, lenient_extra, checked = Counter(), Counter(), 0, 0
    wrong_report_top5, multi_partial, practice = 0, 0, []
    for q in load_questions():
        res = retrieve(q, store, deep)
        gold = lambda r: r.chunk.doc_name == q.doc_name and set(r.chunk.pages) & set(q.gold_pages)  # noqa: E731
        rank = next((r.rank for r in res if gold(r)), None)
        bucket = ("1-5 hit" if rank and rank <= 5 else "6-10 just missed" if rank and rank <= 10
                  else "11-100 ranked low" if rank else "not in top 100")
        buckets[bucket] += 1
        by_type[(q.question_type, bucket)] += 1
        top5 = res[:5]
        if not any(r.chunk.doc_name == q.doc_name for r in top5):
            wrong_report_top5 += 1
        if len(q.gold_pages) > 1 and rank and rank <= 5:
            found = {p for r in top5 if r.chunk.doc_name == q.doc_name for p in r.chunk.pages}
            if not set(q.gold_pages) <= found:
                multi_partial += 1

        lenient = None
        vals = answer_values(answers[q.qid])
        if vals:
            checked += 1
            company = q.doc_name.split("_")[0].upper()
            same_co = [r for r in top5 if r.chunk.doc_name.split("_")[0].upper() == company]
            lenient = bool(rank and rank <= 5) or any(value_in(r.chunk.text, vals[0]) for r in same_co)
            if lenient and not (rank and rank <= 5):
                lenient_extra += 1
        if q.qid in debug and not (rank and rank <= 5):
            practice.append((q.qid, q.doc_name, q.gold_pages, rank, lenient, vals[:1]))

    strict = buckets["1-5 hit"]
    print(f"config: {args.config}\n")
    print("a) Where the gold page ended up (all 150 questions):")
    for b in ["1-5 hit", "6-10 just missed", "11-100 ranked low", "not in top 100"]:
        per_type = {t.split("-")[0]: by_type[(t, b)] for t in ["metrics-generated", "domain-relevant", "novel-generated"]}
        print(f"   {b:<20} {buckets[b]:>3}   by type {per_type}")
    print(f"   wrong report: no chunk of the gold report in the top 5: {wrong_report_top5}")
    print(f"   multi-page questions counted as hits but missing a gold page: {multi_partial}")
    print(f"\nb) Strict vs lenient hit@5 ({checked} questions have an answer number >= 100 to check):")
    print(f"   strict  hit@5: {strict}/150 = {strict / 150:.3f}")
    print(f"   lenient hit@5: {strict + lenient_extra}/150 = {(strict + lenient_extra) / 150:.3f}"
          f"   (+{lenient_extra} misses whose answer number is in a top-5 chunk of the same company)")
    print("\nPractice questions missed (details shown for practice questions only):")
    for qid, doc, pages, rank, len_ok, vals in practice:
        print(f"   {qid} {doc:<36} gold p{pages} rank {rank} | answer number {vals or '-'} in top 5: {len_ok}")


if __name__ == "__main__":
    main()
