# Experiment log

## Rules

- Each experiment changes **one thing** and keeps all earlier changes, so gains add up and each gain can be traced to one change.
- Write the plan and goal **before** running. Write the result **after**.
- Every experiment is scored the same way: all 150 questions, compared with the previous run.
- Tuning and inspection use only the 21 practice questions (see [error_analysis.md](error_analysis.md)).

## Plan overview

| # | Experiment | Problem it fixes | Main goal | Status (hit@5) |
|---|---|---|---|---|
| 0 | Baseline | – | A reference score to compare against | ✅ 0.353 |
| 1 | Company/year filter | Wrong filing | Search only the company and years the question asks about | ✅ 0.433, kept |
| A | One chunk per page | Same page fills several top slots | Keep only the best chunk of each page | ✅ 0.460, kept |
| 2 / 2b | Table-aware chunking | Broken tables, mixed-topic chunks | Keep tables whole and labelled; one topic per chunk | ✅ 0.440 / 0.447, no gain, not kept |
| 3 | Hybrid search (BM25) | Exact words missed | Rank pages with the question's exact terms higher | Next |
| 4 | Reranker | Right page ranked too low | Move close calls (rank 6–10) into the top 5 | Planned |
| 5 | Question rewriting | Wording mismatch | Turn ratio questions into the line items they need | Planned |

**Current best setup:** exp1 chunks (fixed 512) + company/year filter + one chunk per page: **hit@5 0.460**.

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

## exp1: Company/year filter ✅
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

## exp2: Table-aware chunking ✅ (no gain)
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
- **Why practice questions broke (inspected with `scripts/inspect_question.py`):**
  - In both cases the gold page's table chunk reads correctly and its score barely moved (Corning 0.765 → 0.761, Adobe 0.751 → 0.755). They dropped because **competitors scored higher**, not because the gold chunk got worse.
  - **The same page takes several slots.** Smaller chunks split a page into more pieces, and near-identical pieces rank together. Adobe: the 2016 report's page 64 holds ranks 2, 4 and 5. Corning: the 2020 report's page 92 holds ranks 1 and 7.
  - **Dot leaders waste tokens.** Adobe's tables write rows as "Cash and cash equivalents........" with long runs of dots. The dots use up the 512-token limit, so the balance sheet was split into 11 parts with only a few rows each, and each part is mostly dots.
  - **Neighbouring years still compete.** The Y−1 to Y+2 year window lets Adobe's 2016 and 2017 reports and Corning's 2020 and 2022 reports in, and their similar tables take the top slots.
- **Possible follow-ups:** (1) keep only the best chunk per page when building the top 5 (no re-upload needed); (2) strip dot leaders from table rows (needs re-chunking and re-upload).
- **Run:** `results/runs/20261204-182609_exp2_table_chunks_referenced`

## Fix A: one chunk per page in the results ✅
- **Problem:** several chunks of the same page can fill the top 5 (seen in exp2's broken practice questions: Adobe's 2016 report, page 64, held ranks 2, 4 and 5).
- **Change:** fetch 30 candidates, keep only the best-scoring chunk of each page, then take the top 10. Setting: `retrieve.one_chunk_per_page: true`, `fetch_k: 30`. Search only; no re-upload.
- **Tested on both chunk sets** (configs `exp1_one_per_page.yaml`, `exp2_one_per_page.yaml`):

  | | hit@1 | hit@3 | hit@5 | hit@10 | MRR | all_gold@5 |
  |---|---|---|---|---|---|---|
  | exp1 filter | 0.213 | 0.367 | 0.433 | 0.553 | 0.314 | 0.347 |
  | exp1 + one per page | 0.213 | 0.367 | **0.460** | 0.553 | 0.315 | **0.367** |
  | exp2 tables | 0.247 | 0.353 | 0.440 | 0.567 | 0.334 | 0.367 |
  | exp2 + one per page | 0.247 | **0.387** | **0.467** | **0.587** | **0.344** | **0.387** |

  - On both chunk sets: **4 questions fixed, 0 broken** (sign test p = 0.12 each).
  - It cannot break a hit by design: removing extra chunks of *other* pages can only move the gold page up. The gain is small but free, and it also gives the LLM more distinct pages to read.
  - Bigger effect on exp2 (hit@3 0.353 → 0.387), as expected: smaller chunks create more same-page duplicates.
  - **Decision:** keep it on for all later experiments.
- **Runs:** `results/runs/20261204-212029_exp1_one_per_page_referenced`, `results/runs/20261204-212140_exp2_one_per_page_referenced`

## exp2b: Table chunks only (clean retest) ✅ (no gain)
- **Why:** exp2 changed two things at once (table chunks AND smaller text chunks) and had known flaws (dot leaders, over-long chunks, titles picking up the table above). exp2b fixes those and changes **only** the table handling.
- **Change vs `exp1_one_per_page`:** tables get their own chunks (chunker version 2: dot leaders removed, titles stop at the table above and are capped at 100 tokens, over-long rows split, stricter column-years row). Text chunks stay at 512/64 like exp1. Fix A on in both. Config `configs/exp2b_tables_only.yaml`; namespace `table_aware-512-64-44013870`: 30,112 chunks (8,674 tables); 0 of 400 sampled table chunks exceed the model's limit. Adobe's balance sheet: 2 table chunks instead of 11.
- **Result (84-filing corpus, all 150 questions):** ⚖️ **No improvement from table chunks.**

  | | hit@1 | hit@3 | hit@5 | hit@10 | MRR | all_gold@5 |
  |---|---|---|---|---|---|---|
  | exp1 + one per page (no table chunks) | 0.213 | 0.367 | **0.460** | 0.553 | 0.315 | 0.367 |
  | exp2 + one per page (tables + small text) | 0.247 | 0.387 | **0.467** | 0.587 | 0.344 | 0.387 |
  | **exp2b tables only** | 0.227 | 0.367 | **0.447** | 0.547 | 0.315 | 0.373 |

  - vs exp1 + one per page: **7 fixed, 9 broken** (sign test p = 0.80): no measurable effect.
  - Surprise: single-figure (metrics-generated) questions, which tables should help most, broke most (5 broken, 1 fixed; hit@5 0.72 → 0.64). Practice examples: Corning 4 → 6, Amazon 3 → 7. Pfizer improved 6 → 1.
  - All three setups are within noise of each other (differences of 1–3 questions).
- **Conclusion:** with this embedding model (bge-small), keeping tables whole and labelled does not help search find the right page. A possible reason (not yet checked): the "label | value | value" rows embed differently from the plain text the model was trained on. Table chunks may still help **answers**, because the LLM reads clean rows, so they are worth re-testing once answer accuracy is measured.
- **Decision:** use the **exp1 chunks (fixed 512) + filter + one chunk per page** as the base for exp3. It scores the same as the alternatives and is the simplest.
- **Run:** `results/runs/20261205-175754_exp2b_tables_only_referenced`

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
