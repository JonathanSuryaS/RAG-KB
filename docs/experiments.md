# Experiment log

## Rules

- Each experiment changes **one thing** and keeps all earlier changes, so gains add up and each gain can be traced to one change.
- Write the plan and goal **before** running. Write the result **after**.
- Every experiment is scored the same way: all 150 questions, compared with the previous run.
- Tuning and inspection use only the 21 practice questions (see [error_analysis.md](error_analysis.md)).

## Plan overview

| # | Experiment | Problem it fixes | Main goal |
|---|---|---|---|
| 0 | Baseline | – | A reference score to compare against |
| 1 | Company/year filter | Wrong filing | Search only the company and years the question asks about |
| 2 | Table-aware chunking | Broken tables, mixed-topic chunks | Keep tables whole and labelled; one topic per chunk |
| 3 | Hybrid search (BM25) | Exact words missed | Rank pages with the question's exact terms higher |
| 4 | Reranker | Right page ranked too low | Move close calls (rank 6–10) into the top 5 |
| 5 | Question rewriting | Wording mismatch | Turn ratio questions into the line items they need |

Not fixed by search, handled by measurement instead:

| Problem | Goal | How |
|---|---|---|
| Answer elsewhere | Stop counting these as failures | New check: is the answer in the top-5 text? Answer accuracy confirms it. |
| Negative answer | Judge it fairly | Use answer accuracy: does the LLM correctly say "none"? |
| Needs several pages | Know when only part of the info was found | ✅ New score `all_gold@5`: every gold page in the top 5 (added 2026-12-04; earlier runs rescored with `scripts/rescore_runs.py`). The real fix is planned for exp5: split the question into separate searches. |

**Overall goal:** raise hit@5 from **0.353**, know which change fixed which questions, and explain what still fails at the end.

---

## exp0: Baseline ✅
- **Config:** `configs/exp0_baseline.yaml`
- **Setup:** PyMuPDF text, fixed 512-token chunks (64 overlap), bge-small embeddings, Pinecone dense search, top 10 retrieved, top 5 for the LLM.
- **Result (84-filing corpus, all 150 questions):**

  | hit@1 | hit@3 | hit@5 | hit@10 | doc_hit@5 | MRR |
  |---|---|---|---|---|---|
  | 0.173 | 0.280 | **0.353** (95% CI 0.28–0.43) | 0.467 | 0.813 | 0.255 |

  all_gold@5 (every gold page in top 5): 0.287. On the 35 questions needing several pages: any page found 0.371, all pages found 0.086.

  Answer accuracy: _pending_.
- **Notes:** the right filing is usually found (81%), but not the right page. Weakest type: domain-relevant (hit@5 0.16). The 11 practice misses are explained in [error_analysis.md](error_analysis.md).

## exp1: Company/year filter
- **Problem:** wrong filing. Search returns other companies (J&J → CVS, Walmart) or the wrong year (AMD → 2015). Wrong-filing results appear in 8 of the 11 practice misses.
- **Change:** read the company and year from the **question text** (never from the answer key), then only search filings that match.
- **Rules learned from the error analysis:**
  - Allow report years **Y−1 to Y+2**. Y+1 and Y+2: each annual report also shows the two years before it (Pfizer's 2019 question is answered by its 2021 report). Y−1: questions about the outlook for a year are answered by a report written before it (J&J's "expected to accelerate in FY2023?" is answered by its Q4 2022 earnings release). Y−1 was added after testing the filter on the practice questions.
  - Make company names consistent before filtering ("PFIZER" and "Pfizer" are the same company).
  - Handle fiscal-year naming (Ulta's "FY2023" is what Ulta calls "fiscal 2022").
- **Goal:** J&J, Adobe and AMD find their own reports; wrong-filing results drop out of the top 5.
- **How we know it worked:** hit@5 and doc_hit@5 go up; fewer wrong-filing results in the top 5. Count questions fixed and questions broken.
- **Config:** `configs/exp1_company_year.yaml` (only change: `retrieve.metadata_filter: company_year`). Code: `src/query_filter.py`, name list `configs/companies.yaml`.
- **Filter check (before search, `scripts/check_filter.py`):** right company found in 147 of 150 questions (3 name no company and run unfiltered). The gold report is hidden by the filter in **0** questions.
- **Result (84-filing corpus, all 150 questions):** ✅ **Improved.**

  | | hit@1 | hit@3 | hit@5 | hit@10 | doc_hit@5 | MRR |
  |---|---|---|---|---|---|---|
  | exp0 baseline | 0.173 | 0.280 | 0.353 | 0.467 | 0.813 | 0.255 |
  | **exp1 filter** | **0.213** | **0.367** | **0.433** | **0.553** | **0.967** | **0.314** |

  all_gold@5: 0.287 → **0.347**. On the 35 questions needing several pages: any page found 0.371 → 0.514, all pages found 0.086 → 0.143. So most multi-page "hits" are only partly found (18 hits, only 5 with every page).

  - hit@5: 53 → 65 questions. **12 fixed, 0 broken.** Sign test p = 0.0005, so this is very unlikely to be chance.
  - 95% CI for hit@5: 0.35–0.51.
  - Wrong-filing chunks in the top 5 (all 150 questions): 454 → 269 of 750. The rest are other reports from the same company inside the allowed years.
  - By question type (hit@5): metrics-generated 0.56 → **0.70**, domain-relevant 0.16 → 0.24, novel-generated 0.34 → 0.36.
- **Practice misses:** Adobe is fixed (gold page now rank 3). J&J, AMD, AMCOR and Boeing now find the right report higher, but not the gold page. The wording-mismatch questions (3M quick ratio, AMCOR, Verizon) stay missed, as expected: the filter picks the right report, not the right page.
- **Trade-off noticed:** allowing Y−1 lets Verizon's 2021 report back in for its FY2022 question (gold page still rank 8, unchanged).
- **Run:** `results/runs/20261204-152552_exp1_company_year_referenced`

## exp2: Table-aware chunking
- **Problem:** tables are split so numbers lose their labels; some chunks mix many topics (Ulta inventories).
- **Change:** keep each table in one chunk, labelled with its name (e.g. "Consolidated Balance Sheet"); split normal text into smaller chunks.
- **Goal:** table pages match their questions better; single-topic chunks match more sharply.
- **How we know it worked:** hit@5 goes up, especially for metrics-generated questions.
- **Note:** changes the chunks, so it needs a new Pinecone upload (a new namespace).
- **Config:** `configs/exp2_table_chunks.yaml` (keeps the exp1 filter; changes the ingest section). Code: `src/table_chunker.py`. Namespace `table_aware-256-32-517dc0e5`: 49,626 chunks (baseline 23,199), 18% of them tables.
- **Result (84-filing corpus, all 150 questions):** ⚖️ **No clear change.**

  | | hit@1 | hit@3 | hit@5 | hit@10 | doc_hit@5 | MRR | all_gold@5 |
  |---|---|---|---|---|---|---|---|
  | exp1 filter | 0.213 | 0.367 | 0.433 | 0.553 | 0.967 | 0.314 | 0.347 |
  | **exp2 tables** | **0.247** | 0.353 | **0.440** | **0.567** | 0.947 | **0.334** | **0.367** |

  - hit@5: 65 → 66 questions. **10 fixed, 9 broken** (sign test p = 1.00): no evidence it helps or hurts overall.
  - The right page moves to rank 1 more often (hit@1 0.213 → 0.247), but that is also within noise.
  - By question type (hit@5): metrics-generated 0.70 → 0.66, novel-generated 0.36 → 0.42, domain-relevant 0.24 → 0.24.
  - Practice questions: Pfizer fixed (gold income statement 6 → rank 1); Corning broken (4 → 10); Adobe broken (3 → 6).
- **Caveat:** this experiment changed two things together (tables kept whole AND smaller text chunks), so the gains and losses cannot yet be split between them.
- **Run:** `results/runs/20261204-182609_exp2_table_chunks_referenced`

## exp3: Hybrid search (BM25 + embeddings)
- **Problem:** embedding search matches meaning but can miss exact words and terms.
- **Change:** also run a keyword search (BM25) and merge the two result lists.
- **Goal:** pages with the question's exact terms rank higher (e.g. "merchandise inventories").
- **How we know it worked:** hit@5 goes up; check which questions were fixed by exact-word matches.
- **Result:** _pending_

## exp4: Reranker
- **Problem:** the right page is close (rank 6–10) but loses narrowly (Pfizer: rank 6).
- **Change:** fetch more candidates (e.g. 30), then a second model reads the question with each candidate and reorders them.
- **Goal:** close calls move into the top 5.
- **How we know it worked:** hit@5 moves closer to hit@10; MRR goes up.
- **Result:** _pending_

## exp5: Question rewriting
- **Problem:** wording mismatch, the largest real cause (4 of 11 practice misses). Ratio questions use analyst words ("quick ratio"); the page with the numbers is a table that never uses them.
- **Change:** before searching, an LLM rewrites the question into the items it needs, e.g. "Is 3M's quick ratio healthy?" → "3M balance sheet: cash, marketable securities, receivables, current liabilities".
- **Goal:** ratio questions (3M, AMCOR, Verizon) find their balance sheets.
- **How we know it worked:** hit@5 goes up, especially for domain-relevant questions (currently 0.16).
- **Note:** needs the Anthropic API key.
- **Result:** _pending_
