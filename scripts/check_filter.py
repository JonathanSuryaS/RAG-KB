"""Check the experiment 1 filter BEFORE running search.

For every question, read the company and years from the question text (as the filter does),
then use the answer key ONLY to measure the result:
  - Was a company found? Was it the right one?
  - Does the gold report pass the filter, or does the filter hide it?

Details are printed for practice (debug) questions only; held-out questions are counted.

Usage:
    python scripts/check_filter.py
"""

import json
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from src.ingest import doc_meta  # noqa: E402
from src.query_filter import companies, find_companies, find_years, year_range  # noqa: E402


def main() -> None:
    rows = [json.loads(line) for line in open(ROOT / "data/financebench.jsonl")]
    debug = set(json.load(open(ROOT / "data/splits.json"))["debug"])
    outcome = Counter()
    problems = []

    for r in rows:
        gold = doc_meta(r["doc_name"])
        gold_key = next(k for k, c in companies().items() if gold["company"] in c["stored_as"])
        found = find_companies(r["question"])
        rng = year_range(find_years(r["question"]))

        if not found:
            result = "no company named (search unfiltered)"
        elif gold_key not in found:
            result = "WRONG company (gold report hidden)"
        elif rng and not rng[0] <= gold["year"] <= rng[1]:
            result = "right company, WRONG years (gold report hidden)"
        elif rng:
            result = "right company + years (gold report allowed)"
        else:
            result = "right company, no year named (gold report allowed)"
        outcome[result] += 1
        if "hidden" in result or "no company" in result:
            problems.append((r["financebench_id"], result, r["doc_name"], rng, r["question"]))

    print(f"{'Result':<55}Questions")
    for result, n in outcome.most_common():
        print(f"{result:<55}{n}")

    print("\nProblem cases:")
    for qid, result, doc, rng, question in problems:
        if qid in debug:
            print(f"  [practice] {qid}  {result}\n    gold {doc}, allowed years {rng}\n    Q: {question[:150]}")
        else:
            print(f"  [held-out] {qid}  {result}  (not shown)")


if __name__ == "__main__":
    main()
