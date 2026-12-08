"""Ask the RAG system a question and watch every step: filter → search → top 5 pages → answer → grade.

Usage:
    .venv/bin/python scripts/ask.py                         # interactive menu
    .venv/bin/python scripts/ask.py --qid financebench_id_03029
    .venv/bin/python scripts/ask.py --ask "What was Nike's total revenue in FY2019?"
    .venv/bin/python scripts/ask.py --config configs/answers_baseline.yaml   # compare setups

Benchmark questions also show the correct answer, the gold page and the grade. Your own questions
show everything except the grade (there is no reference answer).
Each answer costs one or two LLM calls (answer + judge for text answers); the running cost is shown.
"""

import argparse
import json
import sys
import textwrap
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from src.config import load_config  # noqa: E402
from src.evaluate import load_questions  # noqa: E402
from src.generate import generate  # noqa: E402
from src.grade import grade  # noqa: E402
from src.index import vector_store  # noqa: E402
from src.llm import usage_summary  # noqa: E402
from src.query_filter import find_companies, find_years, year_range  # noqa: E402
from src.retrieve import retrieve, search_texts  # noqa: E402
from src.schema import Question  # noqa: E402

COLOR = sys.stdout.isatty()


def style(text: str, code: str) -> str:
    return f"\033[{code}m{text}\033[0m" if COLOR else text


def header(n: int, title: str) -> None:
    print("\n" + style(f"━━ {n}. {title} " + "━" * max(3, 70 - len(title)), "1;36"))


def wrap(text: str, indent: str = "   ") -> str:
    return textwrap.fill(" ".join(text.split()), width=100, initial_indent=indent, subsequent_indent=indent)


def run(q: Question, cfg: dict, store, reference: str | None, practice: set[str]) -> None:
    benchmark = reference is not None

    header(1, "QUESTION")
    print(wrap(q.question))
    if benchmark:
        group = "practice" if q.qid in practice else "HELD-OUT (only inspect practice questions while building)"
        print(f"   {q.qid} · {q.question_type} · {group}")
        print(f"   gold: {q.doc_name}, page {[p + 1 for p in q.gold_pages]} (PDF viewer numbering)")

    header(2, "FILTER (from the original question)")
    companies, years = find_companies(q.question), find_years(q.question)
    print(f"   company found: {companies or 'none (search all reports)'}")
    print(f"   years found:   {years or 'none'} → report years allowed: {year_range(years) or 'any'}")

    texts = search_texts(q.question, cfg)
    mode = cfg["retrieve"].get("clean_query", "none")
    header(3, f"SEARCH TEXT ({'LLM rewrite' if mode.startswith('rewrite') else 'cleaned question'})")
    for i, text in enumerate(texts["search"], 1):
        label = f"   search {i}: " if len(texts["search"]) > 1 else ""
        print((label + text) if label else wrap(text) + ("" if text != q.question else style("   (unchanged)", "2")))
    if texts["rewrite"]:
        rw = texts["rewrite"]
        print(style(f"   statements/sections: {rw['statements']} | line items/terms: {rw['line_items']}", "2"))
    if texts["rerank"] not in texts["search"] or len(texts["search"]) > 1:
        print(style(f"   reranker judges against: {texts['rerank']}", "2"))

    t = time.time()
    retrieved = retrieve(q, store, cfg)
    k = cfg["retrieve"]["context_k"]
    header(4, f"TOP {k} PAGES FOUND ({time.time() - t:.1f}s) → these go to the LLM")
    for r in retrieved[:k]:
        c = r.chunk
        is_gold = benchmark and c.doc_name == q.doc_name and set(c.pages) & set(q.gold_pages)
        tag = style(" ★ GOLD PAGE", "1;32") if is_gold else ""
        d = r.detail or {}
        how = (f" · meaning-search rank {d['before_rerank']}, reranker rank {d['reranker_rank']}"
               if "reranker_rank" in d else "")
        print(f"   #{r.rank} {c.doc_name}, page {[p + 1 for p in c.pages]} [{c.kind}]{how}{tag}")
        print(style(wrap(c.text[:260] + " …", "      "), "2"))
    if benchmark:
        rank = next((r.rank for r in retrieved if r.chunk.doc_name == q.doc_name
                     and set(r.chunk.pages) & set(q.gold_pages)), None)
        print(f"   gold page rank in top {len(retrieved)}: {rank or 'not found'}")

    t = time.time()
    answer = generate(q, retrieved, cfg)
    header(5, f"ANSWER ({time.time() - t:.1f}s)")
    print(style(wrap(answer.answer), "1"))
    if answer.final_value is not None:
        print(f"   final value: {answer.final_value}")
    cited = ", ".join(f"{cid.rsplit(':', 2)[0]} p{int(cid.rsplit(':', 2)[1]) + 1}"
                      for cid in answer.cited_chunks) or "none"
    print(f"   cited: {cited}")
    if not answer.found:
        print(style("   the model said the pages don't contain the answer", "33"))
    if answer.parse_error:
        print(style("   (the reply was not valid JSON; showing it raw)", "33"))

    if benchmark:
        g = grade(q.question, reference, answer, cfg["evaluate"]["judge_model"])
        header(6, "GRADE")
        print(wrap(f"reference answer: {reference}"))
        mark = style("✔ CORRECT", "1;32") if g["correct"] else style(f"✘ {g['verdict'].upper()}", "1;31")
        print(f"   {mark}  ({g['method']}: {g['reason']})")

    print("\n" + style(f"   cost so far: {usage_summary()}", "2"))


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--config", default=str(ROOT / "configs/answers_best.yaml"))
    ap.add_argument("--qid", help="run one benchmark question and exit")
    ap.add_argument("--ask", help="ask your own question and exit")
    args = ap.parse_args()

    cfg = load_config(args.config)
    print(style(f"Loading {Path(args.config).name} (search model + Pinecone)…", "2"))
    store = vector_store(cfg)
    questions = {q.qid: q for q in load_questions()}
    references = {json.loads(l)["financebench_id"]: json.loads(l)["answer"]
                  for l in open(ROOT / "data/financebench.jsonl")}
    practice_ids = json.load(open(ROOT / "data/splits.json"))["debug"]
    practice = set(practice_ids)

    def own(text: str) -> Question:
        return Question(qid="your-question", question=text, reference_answer="", doc_name="",
                        company="", gold_pages=[])

    if args.qid:
        return run(questions[args.qid], cfg, store, references[args.qid], practice)
    if args.ask:
        return run(own(args.ask), cfg, store, None, practice)

    while True:
        print("\n" + style("Practice questions:", "1"))
        for i, qid in enumerate(practice_ids, 1):
            print(f"  {i:>2}. {questions[qid].question[:95]}")
        choice = input(style("\nPick a number, paste a question id, type your own question, "
                             "or q to quit: ", "1")).strip()
        if choice.lower() in ("q", "quit", "exit", ""):
            break
        try:
            if choice.isdigit() and 1 <= int(choice) <= len(practice_ids):
                qid = practice_ids[int(choice) - 1]
                run(questions[qid], cfg, store, references[qid], practice)
            elif choice in questions:
                run(questions[choice], cfg, store, references[choice], practice)
            else:
                run(own(choice), cfg, store, None, practice)
        except Exception as e:  # keep the menu alive (network errors, rate limits, ...)
            print(style(f"\n   error: {type(e).__name__}: {e}", "31"))


if __name__ == "__main__":
    main()
