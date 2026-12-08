# FinanceBench RAG

> Given long financial filings, can my system find the right page and give the right answer,
> and which design choices measurably improve that?

A retrieval-augmented generation (RAG) system that answers questions about company filings
(10-K, 10-Q, 8-K, earnings releases), built as an **evaluation-driven** project: every design choice
was measured against a baseline on [FinanceBench](https://huggingface.co/datasets/PatronusAI/financebench),
one change at a time, and the failures were analysed question by question.

| | Baseline | Final |
|---|---|---|
| Right page in the top 5 (hit@5) | 0.353 | **0.687** |
| **Correct answers** | 0.393 | **0.640** |

Every answer comes with the report and page numbers it used, so retrieval can be scored separately
from answer generation.

---

## How the final system works

```
question
  1. Filter    read company + year from the question; search only that company's reports
               from one year before to two years after (Pinecone metadata filter)
  2. Rewrite   an LLM rewrites the question into the words filings use:
               "Does 3M have a healthy quick ratio for Q2 2023?"
               → "3M Q2 2023 balance sheet cash and cash equivalents accounts receivable
                  total current liabilities"
  3. Search    meaning search (bge-small embeddings in Pinecone) → 100 candidate pages
  4. Rerank    a cross-encoder (bge-reranker-base) re-scores the 100; its ranking is merged
               with the search ranking (reciprocal rank fusion); one chunk per page → top 5
  5. Answer    the LLM answers the original question from the top 5 pages only, cites the
               pages it used, and says "not found" instead of guessing
  6. Grade     numbers compared in code (1% / rounding tolerance); text answers by an LLM judge
```

**Stack:** Python, LangChain, Pinecone, `BAAI/bge-small-en-v1.5` (embeddings),
`BAAI/bge-reranker-base` (reranker), `deepseek-v4.1-flash-1017` via NibieRouter, an
OpenAI-compatible gateway (rewriting, answers, judge). PDFs parsed with PyMuPDF.

---

## Results

All 150 FinanceBench questions, 84 filings. Each row adds one change to the best setup before it;
❌ rows were tested and dropped.

| Step | Change | hit@5 | Correct answers | Kept? |
|---|---|---|---|---|
| Baseline | Fixed 512-token chunks, meaning search | 0.353 | 0.393 | – |
| Exp 1 | + company/year filter | 0.433 | | ✅ |
| Fix A | + one chunk per page in the results | 0.460 | | ✅ |
| Cleaning | + remove answer-format instructions from the search text | 0.500 | | ✅ |
| Exp 4 | + reranker, merged with the search ranking | 0.540 | 0.520 | ✅ |
| **Step 3a** | **+ LLM rewrites the question into filing terms** | **0.687** | **0.640** | ✅ |
| Exp 2 / 2b | Table-aware chunks (tables kept whole and labelled) | 0.447 | | ❌ no gain |
| Exp 3 | Hybrid search: BM25 keyword + meaning search | 0.287 | | ❌ worse |
| A3 | Tables and text searched separately | 0.467 | | ❌ no gain |
| Exp 4 alone | Reranker replacing the search ranking | 0.413 | | ❌ worse |
| 3a-B | Rewrite + original merged, reranker judging the original | 0.567 | | ❌ weaker than 3a-A |

- **Significance:** each kept step was compared question by question with the previous best. The two
  largest gains are clearly not chance: the filter (12 fixed, 0 broken) and the rewrite
  (answers: 27 fixed, 9 broken, sign test p = 0.004). Smaller steps are consistent but individually noisy.
- **By question type** (final): single-figure questions 45/50 correct, expert-written 28/50,
  analyst-style 23/50.
- **Strict vs lenient pages:** FinanceBench marks one gold page, but answers often appear on several.
  Counting a top-5 page that contains the answer's number: **0.713** (strict 0.687).
- Full metrics (hit@1/3/10, MRR, all-pages-found, by type) for every run: [results/results.csv](results/results.csv);
  per-experiment write-ups: [docs/experiments.md](docs/experiments.md).

---

## What I learned

1. **Wording mismatch was the biggest problem, and an LLM rewrite fixed most of it.** Questions use
   analyst words ("quick ratio", "capex"); the pages with the numbers say "Total current assets" and
   "Purchases of property, plant and equipment". Searching in filing terms took single-figure questions
   from 40 to 49 of 50 in the top 5.
2. **Hybrid keyword search made things worse here.** Keyword search found the gold page in its top 5
   for only 1 of 50 single-figure questions: the questions carry template instructions ("answer in USD
   millions"), and the answers sit in number tables with few words. One hand-picked example had
   suggested a big gain; across 150 questions the effect was the opposite.
3. **A reranker alone hurt; merged with search it helped.** The cross-encoder rescued text pages but
   undervalued number-heavy tables (median 30% numbers on the pages it broke vs 17% on those it fixed).
   Merging its ranking with the search ranking kept the best of both (0.413 alone → 0.540 merged).
4. **Table-aware chunking didn't help retrieval** in three variants. With this embedding model, the
   shape of table chunks wasn't the bottleneck.
5. **The removal of the company name backfired** (0.500 → 0.280): financial statements start with the
   company's name in their heading, so it helps search find them.
6. **The model declines rather than guesses:** in the final run, 30 answers say "not found",
   17 are wrong and 7 partly correct. Most failures are retrieval failures, not hallucinations.

---

## What still fails

54 of 150 answers are not correct. Read one by one, they fall into these kinds
([full list](docs/results_rewrite_a.md), [summary](docs/error_analysis.md)):

| Kind | ~Count | Example | Fixable? |
|---|---|---|---|
| Calculations needing two statements | 10 | Inventory turnover needs the income statement **and** the balance sheet; only one is found | Yes: sub-questions |
| Specific facts in the notes | 12 | "What are the geographies that American Express primarily operates in?" | Hard |
| Quarterly reports and press releases | 9 | JPMorgan segment results for one quarter; near-identical quarters compete | Possibly |
| Definition differences with the reference | 7 | Quick ratio: cash + receivables (0.85) vs the reference's broader definition (0.96) | No: benchmark ambiguity |
| Incomplete answers | 6 | 1 of 2 acquisitions; 1 of 2 credit agreements | Partly |
| Genuine model mistakes | 3–5 | "Debt increased from $150,868M to $150,639M" (a decrease) | Partly: self-check |
| "Explain why" questions | 3 | "What drove gross margin change for J&J?" | Hard |
| Question names no company | 3 | "Were there any board nominees with substantially more votes against…?" | No |
| Judgement calls | 2 | Same quick ratio (0.55), different conclusion on whether it's "healthy" | No |

About 12 failures can't reasonably be fixed by the system, so a realistic ceiling for this design is
around 70–75%.

---

## Evaluation protocol

- **Data:** the [FinanceBench](https://huggingface.co/datasets/PatronusAI/financebench) open sample:
  150 expert questions with reference answers and the gold document + page (CC-BY-NC-4.0). Searched
  corpus: the 84 filings the questions refer to. Data and PDFs are not committed.
- **hit@k:** a top-k chunk comes from the gold report **and** a gold page. Also reported: hit@1/3/10,
  MRR, all-gold-pages-found@5 (for 35 questions that need several pages), and a lenient hit@5.
- **Answer accuracy:** plain-number references (52 of 150) graded in code (within 1%, or one unit of the
  reference's last decimal place); other answers graded by an LLM judge. 27 graded practice answers were
  checked by hand ([docs/judge_check.md](docs/judge_check.md)): mostly fair, errors in both directions.
- **Question sets:** 21 practice questions could be inspected while building; the other 129 were only
  counted. **On 2026-12-07 all failures, including held-out questions, were read**; step 3a was designed
  after that, with general instructions frozen before scoring.
- **Reproducibility:** each run stores its resolved config and git commit. Reranker scores and LLM
  rewrites are cached, so reruns of a config give the same retrieval. LLM answers can vary slightly
  between runs, so differences of a few questions are noise.

## Limitations

- Searched over the 84 referenced filings only, not the full 368-filing collection (which adds the same
  companies' other years and makes search harder).
- The rule-based question cleaning matches FinanceBench's question templates; the LLM rewrite (step 3a)
  is the general version.
- PDF parsing is imperfect for some tables; SEC HTML filings would give cleaner tables but would break
  page-level scoring against FinanceBench's PDF pages.
- Faithfulness (whether every claim is supported by the cited pages) is not measured.
- One LLM for rewriting, answering and judging.

## Next steps (not done)

- **Sub-questions:** split questions needing several statements into one search per statement
  (targets ~16 failures).
- **Full 368-filing corpus** test.
- **Long-context reference:** give the LLM the whole filing, to measure how much retrieval still loses.
- **Document-type boost** for questions about a specific quarter or press release.
- **Agent-style search:** let the LLM search again when its answer is incomplete.

---

## Quickstart

```bash
uv venv && source .venv/bin/activate
uv pip install -e ".[dev]"
cp .env.example .env        # PINECONE_API_KEY, LLM_API_KEY, LLM_BASE_URL

python scripts/download_data.py                 # questions + referenced PDFs -> data/
python scripts/setup_pinecone.py                # create the Pinecone index
python -m src.index --config configs/rewrite_a.yaml          # chunk, embed, upload

python scripts/ask.py                           # interactive: watch one question go through
uv pip install -e ".[api]" && uvicorn api.main:app --port 8000   # web API; try it at http://localhost:8000/docs
python -m src.evaluate --config configs/rewrite_a.yaml       # score all 150 (~20 min, ~Rp2,000)
python -m src.evaluate --config configs/rewrite_a.yaml --limit 5        # quick test
python -m src.evaluate --config configs/exp0_baseline.yaml --retrieval-only   # pages only, no LLM
```

`scripts/ask.py` shows every step for one question: the filter, the rewritten search text, the top 5
pages (with search and reranker ranks, gold page marked), the answer with cited pages, and the grade.
You can also type your own question.

## Repository layout

```
src/          pipeline
  ingest.py, table_chunker.py   PDF parsing and chunking
  index.py                      embeddings + Pinecone upload
  query_filter.py               company/year filter (configs/companies.yaml)
  query_clean.py, query_rewrite.py   cleaning and LLM rewriting of the search text
  retrieve.py, keyword_search.py     search, hybrid, reranker merge
  generate.py, grade.py, llm.py      LLM answer, grading, LLM client
  evaluate.py                   scoring harness
configs/      one YAML per experiment; configs/rewrite_a.yaml is the final setup
scripts/      ask.py (interactive demo), miss_analysis.py, inspect_question.py, data and index setup
docs/         experiments.md (every experiment), error_analysis.md, results_rewrite_a.md (all 150
              results), judge_check.md, talking_points.md, brief.md
results/      results.csv (all runs, committed); per-run predictions (not committed)
tests/        filter, cleaning, rewriting and grading tests (pytest)

In progress (product roadmap, see docs/architecture.md):
api/          FastAPI backend wrapping src/ (/ask, /questions, /companies, /pages/…png)  ✅ docs/api.md
ui/           user interface (chat, cited PDF pages)
docker/, docker-compose.yml   containers
.github/workflows/            CI
deploy/       cloud deployment and guardrails
```
