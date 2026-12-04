"""Show one question's retrieval result side by side with its gold page, for error analysis.

Reads only saved files (no Pinecone, no cost):
  - the run's predictions.jsonl  -> what was retrieved, at which rank
  - indexes/chunks/<namespace>/  -> the text of each chunk

Usage:
    python scripts/inspect_question.py --list                     # practice questions + their result
    python scripts/inspect_question.py financebench_id_00702      # one question, top 5
    python scripts/inspect_question.py financebench_id_00702 --top 10 --chars 1500

Note: page numbers here are 0-indexed (FinanceBench's convention). In a PDF viewer,
page 56 here is page 57.
"""

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from src.config import load_config, namespace_for  # noqa: E402

DEFAULT_RUN = "results/runs/20261201-225212_exp0_baseline_referenced"


def load_chunk_texts(ns: str, doc: str) -> dict[str, dict]:
    path = ROOT / "indexes/chunks" / ns / f"{doc}.jsonl"
    with open(path) as f:
        return {c["chunk_id"]: c for c in map(json.loads, f)}


def show(text: str, chars: int) -> str:
    body = text if len(text) <= chars else text[:chars] + f"\n   [... {len(text) - chars} more characters]"
    # PDF tables extract as one value per line; join them so a table row fits on screen.
    return " ".join(body.split())


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("qid", nargs="?")
    ap.add_argument("--run", default=DEFAULT_RUN)
    ap.add_argument("--top", type=int, default=5)
    ap.add_argument("--chars", type=int, default=800)
    ap.add_argument("--list", action="store_true")
    args = ap.parse_args()

    run = ROOT / args.run
    cfg = load_config(run / "config.yaml")
    ns = namespace_for(cfg)
    preds = {p["qid"]: p for p in map(json.loads, open(run / "predictions.jsonl"))}
    rows = {r["financebench_id"]: r for r in map(json.loads, open(ROOT / "data/financebench.jsonl"))}
    debug = json.load(open(ROOT / "data/splits.json"))["debug"]

    if args.list or not args.qid:
        print(f"{'qid':<24}{'result':<19}{'gold':<44}question")
        for qid in debug:
            p = preds[qid]
            r = p["page_rank"]
            res = f"HIT rank {r}" if r and r <= 5 else (f"miss rank {r}" if r else "miss (not top 10)")
            print(f"{qid:<24}{res:<19}{p['doc_name'] + ' p' + str(p['gold_pages']):<44}"
                  f"{rows[qid]['question'][:60]}")
        return

    if args.qid not in debug:
        print(f"Note: {args.qid} is a HELDOUT question. We agreed to only inspect practice (debug) "
              "questions until the final error analysis.\n")
    p, row = preds[args.qid], rows[args.qid]
    print(f"QUESTION   {row['question']}")
    print(f"ANSWER     {row['answer']}")
    print(f"GOLD       {p['doc_name']} page(s) {p['gold_pages']}  (PDF viewer: "
          f"{[g + 1 for g in p['gold_pages']]})")
    print(f"RESULT     gold page rank: {p['page_rank']}   first chunk from gold filing: {p['doc_rank']}")

    print("\n" + "=" * 30 + f" TOP {args.top} RETRIEVED " + "=" * 30)
    cache: dict[str, dict] = {}
    for hit in p["retrieved"][: args.top]:
        doc = hit["doc_name"]
        cache.setdefault(doc, load_chunk_texts(ns, doc))
        mark = ("GOLD PAGE" if doc == p["doc_name"] and set(hit["pages"]) & set(p["gold_pages"])
                else "right filing" if doc == p["doc_name"] else "WRONG FILING")
        print(f"\n#{hit['rank']}  score {hit['score']:.3f}  {hit['chunk_id']}  [{mark}]")
        print("   " + show(cache[doc][hit["chunk_id"]]["text"], args.chars))

    print("\n" + "=" * 30 + " GOLD PAGE CHUNK(S) " + "=" * 30)
    gold_chunks = load_chunk_texts(ns, p["doc_name"])
    for cid, c in gold_chunks.items():
        if set(c["pages"]) & set(p["gold_pages"]):
            print(f"\n{cid}")
            print("   " + show(c["text"], args.chars))


if __name__ == "__main__":
    main()
