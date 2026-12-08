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
| 3 | Hybrid search (BM25) | Exact words missed | Rank pages with the question's exact terms higher | ❌ 0.287 (variant 0.387), worse, not kept |
| A2 | Clean the question | Instruction text pulls search to wrong pages | Search with the real question only | ✅ 0.500, kept (company removal: 0.280, not kept) |
| A3 | Tables and text searched separately | Tables lose to text in one ranking | Guarantee tables some slots | ❌ 0.467, no gain, not kept |
| 4 | Reranker | Right page ranked too low | Move close calls (rank 6–10) into the top 5 | ❌ alone 0.413; ✅ **merged with meaning search 0.540, kept** |
| 3a (5) | Question rewriting with the LLM | Wording mismatch | Search in the words filings use (statements, line items) | ✅ **0.687 hit@5, 0.640 answers, kept** (version A) |

**Current best setup:** exp1 chunks (fixed 512) + company/year filter + **LLM question rewrite** (search and reranker use the rewrite) + 100 candidates re-scored by a reranker, merged with meaning-search ranking + one chunk per page + LLM answer from the top 5: **hit@5 0.687, correct answers 0.640** (`configs/rewrite_a.yaml`).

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

## exp3: Hybrid search (BM25 + embeddings) ❌ (made search worse)
- **Problem:** embedding search matches meaning but can miss exact words and terms.
- **Change vs `exp1_one_per_page`:** `retrieve.mode: hybrid`. For each question, meaning search (Pinecone) and keyword search (BM25, `src/keyword_search.py`) each return their top 30, filtered by the same company/year filter. The two lists are merged with Reciprocal Rank Fusion (each chunk scores the sum of 1/(60 + its rank) in each list), then one chunk per page, top 10. Config `configs/exp3_hybrid.yaml`. Settings (30 per list, constant 60) were fixed before running.
- **Design notes:**
  - LangChain's `EnsembleRetriever` does the same merge, but its BM25 side cannot apply our per-question company/year filter without rebuilding the index for every question, so the merge is written out in `src/retrieve.py`.
  - BM25 is built over the reports the filter allows, not all 84. Over all 84, the company name ("Ulta", "Beauty") counted as a rare, strong word and dominated, although the filter already limits the search to that company (found while testing on the Ulta inventories practice question).
- **Result (84-filing corpus, all 150 questions):** ❌ **Significantly worse.**

  | | hit@1 | hit@3 | hit@5 | hit@10 | MRR | all_gold@5 |
  |---|---|---|---|---|---|---|
  | exp1 + one per page (meaning search only) | 0.213 | 0.367 | **0.460** | 0.553 | 0.315 | 0.367 |
  | **exp3 hybrid, 30 per list** | 0.127 | 0.213 | **0.287** | 0.507 | 0.209 | 0.247 |
  | exp3 variant, 10 per list (sensitivity check) | 0.160 | 0.300 | **0.387** | 0.540 | 0.260 | 0.313 |

  - exp3: **10 fixed, 36 broken** (sign test p = 0.0002). Variant: 7 fixed, 18 broken (p = 0.04). Both are clearly worse, not chance.
  - The variant was tried after seeing that the merge favours chunks that are mediocre in *both* lists over chunks that are best in *one*. It is reported as a sensitivity check, not as a tuned result; both were scored on the same 150 questions.
  - Damage is concentrated in single-figure (metrics-generated) questions: hit@5 0.72 → 0.22 (26 of the 36 broken questions).
- **Why:** keyword search alone finds the gold page in its top 5 for only **1 of 50** single-figure questions (domain-relevant 11/50, novel-generated 17/50).
  - These questions are templated with instruction text, e.g. "Give a response to the question by relying on the details shown in the cash flow statement" or "Answer in units of percents and round to one decimal place". Words like *response, details, relying, amount, statement* match narrative text, not tables.
  - The gold pages are financial statements: mostly numbers, few words, and line items worded differently from the question ("Purchases of property, plant and equipment" vs "capital expenditure").
  - So for 3M's capex question, keyword search's top 5 are all narrative pages sharing words like "details", "response", "amount"; the cash flow statement is not among them. Merging these lists pushes good meaning-search results out of the top 5.
- **Lesson:** the single-question demo (Ulta inventories) suggested a big gain; across 150 questions the effect is the opposite. One hand-picked example is not evidence.
- **Decision:** do not keep hybrid search. Possible follow-ups if revisited: strip the instruction text from questions before keyword search, give meaning search more weight in the merge, or use keyword search only for question types where it works (novel-generated). Each would need its own test.
- **Runs:** `results/runs/20261206-135541_exp3_hybrid_referenced`, `results/runs/20261206-135704_exp3_hybrid_fetch10_referenced`

## Clean the question before searching (article idea A2) ✅ (instructions only)
- **Source:** idea from H. Kamath, "Building Agentic Retrieval for Financial Analysis" (kamathhrishi.substack.com, Jan 2026): rephrase sub-questions without the company name before searching. Experiment 3 also showed instruction text pulling keyword search to the wrong pages.
- **Change vs `exp1_one_per_page`:** `retrieve.clean_query`, the text that is searched (the company/year filter still reads the original question). Code `src/query_clean.py`; rules written from the 21 practice questions only. Two versions, both planned before running:
  - `instructions`: remove answer-format text ("Answer in units of percents and round to one decimal place", "If the quick ratio is not relevant ... explain why", "You are an investment banker ..."), but keep statement names mentioned in it ("cash flow statement") and definitions. Changes 66 of 150 questions; total question words 4,051 → 3,139.
  - `instructions_company`: also remove the company's names (the article's version). Changes 147 of 150.
- **Result (84-filing corpus, all 150 questions):**

  | | hit@1 | hit@3 | hit@5 | hit@10 | MRR | all_gold@5 |
  |---|---|---|---|---|---|---|
  | exp1 + one per page (original question) | 0.213 | 0.367 | 0.460 | 0.553 | 0.315 | 0.367 |
  | **instructions removed** | 0.213 | **0.387** | **0.500** | **0.593** | **0.330** | **0.413** |
  | instructions + company removed | 0.087 | 0.247 | 0.280 | 0.407 | 0.176 | 0.260 |

  - **Instructions removed: 8 fixed, 2 broken** (sign test p = 0.11). Consistent gain, though too few questions to rule out chance. Domain-relevant hit@5 0.26 → 0.36. Practice: 3M capex now found at rank 2 (was outside the top 10).
  - **Company also removed: 15 fixed, 42 broken** (p = 0.0005): clearly worse, mostly single-figure questions (30 broken).
- **Why removing the company name hurt:** financial statements start with the company's name in their heading, e.g. "COSTCO WHOLESALE CORPORATION CONSOLIDATED BALANCE SHEETS"; notes and narrative chunks mostly don't. With the name in the question, meaning search matches those statement headings. Without it, Costco's balance sheet fell from rank 1 to rank 5, below notes pages. The article's advice probably fits its setup (tables searched separately), not ours.
- **Decision:** keep `clean_query: instructions`. **New best: hit@5 0.500.** Drop company-name removal.
- **Runs:** `results/runs/20261206-213024_clean_instructions_referenced`, `results/runs/20261206-213356_clean_instructions_company_referenced`

## A3: Search tables and text separately (article idea) ❌ (no gain)
- **Source:** H. Kamath's article ("separating text and table retrieval").
- **Change:** uses the exp2b chunks (each chunk labelled table or text in Pinecone) with question cleaning. Two searches per question, tables only and text only, then alternated (table, text, table, ...), starting with the list whose best match scores higher. Config `configs/a3_tables_separate.yaml`. Comparison point with the same chunks in one mixed ranking: `configs/a3_tables_mixed.yaml`.
- **Result (all 150 questions):**

  | | hit@1 | hit@3 | hit@5 | hit@10 | MRR | all_gold@5 |
  |---|---|---|---|---|---|---|
  | current best: fixed chunks + cleaning (`clean_instructions`) | 0.213 | 0.387 | **0.500** | 0.593 | 0.330 | 0.413 |
  | table chunks + cleaning, one mixed ranking | 0.247 | 0.420 | 0.487 | 0.573 | 0.345 | 0.400 |
  | **table chunks + cleaning, searched separately (A3)** | 0.247 | 0.393 | 0.467 | 0.587 | 0.339 | 0.367 |

  - Separate vs mixed: 4 fixed, 7 broken (p = 0.55). Mixed table chunks vs current best: 7 fixed, 9 broken (p = 0.80). No gain either way.
- **Why (likely):** blind alternation gives tables fixed slots (2 and 4) even when text matches better, pushing out right text pages. The article had an LLM decide whether a question needs a table or text; alternation is a cruder version.
- **Conclusion:** table chunks have now been tried three ways (exp2, exp2b, A3) without improving retrieval. Tables may still be reached better by name (idea A4) or by an LLM choosing them.

## exp4: Reranker ❌ (worse overall, but fixes a different set of questions)
- **Problem:** the right page is found but ranked too low (rank 6–10, or further down).
- **Change vs `clean_instructions` (current best):** fetch 100 candidates; a cross-encoder (`BAAI/bge-reranker-base`, run locally; it reads the question and each chunk together and scores the fit) re-scores all 100; then one chunk per page, top 10. Model chosen before running as a common default, not tuned. Config `configs/exp4_rerank.yaml`. ~11 s per question on an M1 (Apple GPU).
- **Result (all 150 questions):**

  | | hit@1 | hit@3 | hit@5 | hit@10 | MRR | all_gold@5 |
  |---|---|---|---|---|---|---|
  | current best (`clean_instructions`) | 0.213 | 0.387 | **0.500** | 0.593 | 0.330 | 0.413 |
  | **+ reranker** | 0.160 | 0.340 | **0.413** | 0.573 | 0.274 | 0.347 |

  - **19 fixed, 32 broken** (sign test p = 0.09): worse overall, though not far enough to rule out chance completely.
  - By type (hit@5): domain-relevant 0.36 → 0.18 (14 broken), metrics-generated 0.74 → 0.60, novel-generated 0.40 → 0.46 (9 fixed, 6 broken).
  - It does find pages meaning search buried: in the 19 fixed questions, the gold chunk sat at positions 6–79 of the 100 candidates before reranking. Practice: Ulta inventories (not in top 10 → 1), Pfizer (6 → 1), AMD (→ 3), Ulta acquisitions (→ 5).
  - But it broke table-answer questions: 3M capex (2 → 9), Adobe (3 → 8), Amazon (3 → 7).
- **Why (supported, not proven):** the gold pages it broke are more number-heavy (median 30% of words are numbers) than the ones it fixed (median 17%). `bge-reranker-base` was trained on ordinary text passages and seems to undervalue table-like pages full of numbers, which hold most single-figure and ratio answers.
- **Decision:** do not keep the reranker as is. Ideas if revisited (each its own test): combine the reranker score with the meaning-search score instead of replacing it; rerank only the top ~30; try a larger or finance-trained reranker; or rerank only text chunks.
- **Runs:** `results/runs/20261206-220629_exp4_rerank_referenced`, and the A3 runs with names `a3_tables_mixed` / `a3_tables_separate`.

## Phase 1: making the reranker work ✅ (merged reranker kept)
- **Why:** the plain reranker (exp4) fixed 19 questions but broke 32, mostly number-heavy table pages. Phase 1 tried three ways to keep its gains without its losses. All settings were fixed before running; every run is reported.
- **Code:** reranker scores are now cached per model in `indexes/rerank_scores/` (rerunning 150 questions: 27 s → under 1 s per 2 questions), and `retrieve.rerank_fusion: rrf` merges the reranker's ranking with the original ranking (each contributes 1/(60 + rank)) instead of replacing it.
- **Results (all 150 questions):**

  | | hit@1 | hit@3 | hit@5 | hit@10 | MRR | all_gold@5 |
  |---|---|---|---|---|---|---|
  | current best before Phase 1 (`clean_instructions`) | 0.213 | 0.387 | 0.500 | 0.593 | 0.330 | 0.413 |
  | reranker alone (exp4 rerun: same result as before) | 0.160 | 0.340 | 0.413 | 0.573 | 0.274 | 0.347 |
  | **try 1: reranker merged with meaning search** | **0.240** | **0.453** | **0.540** | **0.627** | **0.364** | **0.460** |
  | hybrid + cleaned question, no reranker | 0.133 | 0.220 | 0.307 | 0.527 | 0.218 | 0.260 |
  | try 3: hybrid (50 + 50) → reranker (the article's setup) | 0.167 | 0.340 | 0.400 | 0.587 | 0.279 | 0.340 |
  | try 3, merged | 0.153 | 0.313 | 0.420 | 0.607 | 0.271 | 0.347 |

  - **Try 1 vs current best: 14 fixed, 8 broken** (sign test p = 0.29). Not statistically conclusive on its own, but **every** score improves (hit@1, hit@3, hit@5, hit@10, MRR, all_gold@5) and all three question types improve (metrics-generated 37 → 40, domain-relevant 18 → 19, novel-generated 20 → 22 of 50). No practice question got worse; practice gains: Pfizer 6 → 2, AMD not in top 10 → 5, Ulta acquisitions not in top 10 → 4.
  - **Why merging works:** the reranker lifts text pages that meaning search buried (AMD's gold page was 19th before reranking, 3rd by the reranker), while meaning search's ranking keeps table pages the reranker undervalues from falling out of the top 5.
  - **Hybrid + cleaned question (0.307)** is barely better than exp3 (0.287): instruction text was not the main reason hybrid failed. Keyword search still cannot find number tables whose wording differs from the question.
  - **The article's setup (hybrid → reranker) reached 0.400, merged 0.420**: better than hybrid alone, still below meaning search alone.
  - **Try 2 (stronger reranker `BAAI/bge-reranker-v2-m3`) was stopped** at ~34 of 150 questions (~26 s per question); its scores so far are cached, so it can resume later.
- **Decision:** keep **reranker merged with meaning search** (`configs/exp4_rerank_fused.yaml`). **New best: hit@5 0.540.** Cost: ~11 s extra per question on an M1 for new questions (cached for these 150).
- **Run:** `results/runs/20261207-001735_exp4_rerank_fused_referenced` (an earlier run with this name was invalid: the search code had been reverted mid-run, so it did not merge; it was deleted).

## Step 2: answers ✅
- **What:** the LLM (`deepseek-v4.1-flash-1017` via NibieRouter, `src/llm.py`) answers from the top 5 chunks only, citing which excerpts it used, and says "not found" instead of guessing (`src/generate.py`). Grading (`src/grade.py`): plain-number references (52 of 150) in code, within 1% or one unit of the reference's last decimal; other answers by an LLM judge. Configs `configs/answers_best.yaml` (search = `exp4_rerank_fused`) and `configs/answers_baseline.yaml` (search = `exp0_baseline`). Interactive viewer: `scripts/ask.py`.
- **Result (84-filing corpus, all 150 questions):**

  | Search setup | hit@5 | **Correct answers** | Partially correct | Said "not found" | Answered but wrong |
  |---|---|---|---|---|---|
  | Baseline | 0.353 | **0.393** (59), 95% CI 0.32–0.47 | 3 | 79 | 9 |
  | Best (filter + cleaning + merged reranker) | 0.540 | **0.520** (78), 95% CI 0.44–0.60 | 5 | 54 | 13 |

  - **Best vs baseline: 25 questions fixed, 6 broken** (sign test p = 0.0009): better search clearly gives better answers.
  - By question type (correct, best setup): single-figure 0.68, analyst-style 0.38, expert-written 0.50.
  - **When the gold page is in the top 5, 79% of answers are correct** (64 of 81); 10 of those 81 still say "not found" (e.g. the chunk of the right page lacks the needed row, or a second page is needed).
  - **When the gold page is missed, 20% are still correct** (14 of 69): the answer was on another page, confirming that the strict page score undercounts.
  - The model mostly **declines rather than guesses**: 54 "not found" vs 13 wrong answers. Most remaining errors are retrieval failures, not hallucinations.
  - Code-graded numbers: 92% correct when the model answered (n=38); judge-graded: 74% (n=58).
- **Judge check:** 27 practice answers reviewed in [judge_check.md](judge_check.md). Mostly fair; one case too strict (Ulta fiscal-year naming), one ambiguous (J&J adjusted vs adjusted operational EPS), and one held-out case too lenient (1.5 vs 1.7 margin decline).
- **Cost:** about Rp1,900 per 150-question run (~208 LLM calls, ~476k input + 51k output tokens, 37k of them thinking). 1 question per run used up the 4,096-token thinking limit and was recorded as "no answer".
- **Runs:** `results/runs/20261207-143137_answers_best_referenced`, `results/runs/20261207-145019_answers_baseline_referenced`
- **Held-out inspection (2026-12-07):** at the user's request, all 72 failures of `answers_best`, including held-out questions, were read one by one ([failures_best.md](failures_best.md)). From here on, the held-out scores are no longer an untouched test: later experiments were designed after seeing these failures, and the README must say so.

## Step 3a: question rewriting with the LLM ✅ (version A kept)
- **Problem:** the main remaining failure was wording mismatch: questions use analyst words ("quick ratio", "capital intensive", "capex") that the page holding the numbers never contains, so search found pages that *talk about* the topic instead of the statement. Also, rule-based cleaning missed new phrasings (e.g. "Respond to the question by assuming the perspective…", in 3 held-out questions).
- **Change:** before searching, the LLM rewrites the question into filing terms: the statement(s) and line items as filings write them, or the report section for text questions, keeping company and year (`src/query_rewrite.py`). Rewrites are cached per question in `indexes/rewrites/`, so reruns are free and identical; an unusable reply falls back to the cleaned question (0 of 150 fell back). The filter and the answer step still use the original question.
- **Prompt:** version 1 produced long keyword lists (avg 21 words, up to 37) on the 21 practice questions; a length rule was added **before any scoring** (version 2: avg 12 words, max 16), then frozen. Examples (v2):

  | Question (shortened) | Rewrite |
  |---|---|
  | Does 3M have a healthy liquidity profile based on its quick ratio for Q2 FY2023? | 3M Q2 2023 balance sheet cash and cash equivalents accounts receivable total current liabilities |
  | FY2022 unadjusted EBITDA less capex for PepsiCo? (Define… Respond… as an investment analyst…) | PepsiCo FY2022 income statement operating profit cash flow depreciation amortization purchases property plant equipment |
  | Does American Water Works have positive working capital (FY2022)? | American Water Works FY2022 Consolidated Balance Sheets Total current assets Total current liabilities liquidity |
  | Roughly how many times has JnJ sold its inventory in FY2022? | Johnson & Johnson FY2022 Cost of products sold Inventories balance sheet income statement inventory turnover |
  | AMD segment that grew most FY21→FY22 (excl. Embedded)? | AMD fiscal 2022 segment net revenue Computing and Graphics Enterprise Embedded Semi-Custom (outdated segment names: a weak rewrite) |

- **Two versions, both planned before running:**
  - **A (`configs/rewrite_a.yaml`):** search AND rerank with the rewrite.
  - **B (`configs/rewrite_b.yaml`):** candidates from the cleaned question AND the rewrite (two searches merged by rank); the reranker judges against the cleaned question.
- **Result, pages (all 150 questions):**

  | | hit@1 | hit@3 | hit@5 | hit@10 | MRR | all_gold@5 |
  |---|---|---|---|---|---|---|
  | current best before (`answers_best`) | 0.240 | 0.453 | 0.540 | 0.627 | 0.364 | 0.460 |
  | **A: rewrite for search + reranker** | **0.440** | **0.633** | **0.687** | **0.773** | **0.550** | **0.613** |
  | B: both texts, reranker judges original | 0.253 | 0.500 | 0.567 | 0.693 | 0.392 | 0.480 |

  - **A: 31 fixed, 9 broken** (p = 0.001). By type (hit@5): single-figure 40 → **49**/50, analyst-style 19 → **30**/50, expert-written 22 → 24/50.
  - **B: 6 fixed, 2 broken** (p = 0.29). Why B is weaker: the reranker still judges against the original wording, so the statements the rewrite found get scored down again (3M quick ratio: the balance sheet was #2 from the rewrite search but scored 0.003 against "liquidity profile… quick ratio" and ended #13; in A it scored 0.996 and ended #1).
- **Result, answers (version A, all 150 questions):**

  | | Correct | Partially | Said "not found" | Answered but wrong |
  |---|---|---|---|---|
  | current best before | 0.520 (78) | 5 | 54 | 13 |
  | **A** | **0.640 (96)**, 95% CI 0.57–0.71 | 7 | 30 | 17 |

  - **27 fixed, 9 broken** (p = 0.004). Single-figure questions 34 → **45**/50 (90%), analyst-style 19 → 23, expert-written 25 → 28.
  - Examples: PepsiCo EBITDA less capex now exactly right ($11,512M + $2,763M − $5,207M = $9,068M); American Water working capital exactly right (−$1,561M).
  - Of the 9 broken: 3 are retrieval changes (e.g. JPMorgan VaR, gold rank 1 → 7); 6 kept the same gold page but the answer or grade changed with the other pages in the top 5 (e.g. AMD misread which cash flow was largest). Small differences between runs are noisy.
- **The failures shifted** (all 54 listed in [results_rewrite_a.md](results_rewrite_a.md)): search misses 55 → 31; "right page found, answer differs" 7 → 18. Those 18, read one by one: 7 definition differences (e.g. quick ratio as cash + receivables vs the reference's broader definition; PayPal working capital), 6 incomplete answers (often a second page missing), 3 genuine calculation/reading mistakes (e.g. "debt increased from $150,868M to $150,639M"), 2 judgement calls (same numbers, different conclusion). About 10 of the 54 failures are arguably not real errors.
- **Robustness fix found here:** the judge call can also run out of thinking tokens; it now uses 4,096 and records "judge_error" instead of stopping the run (0 occurred in the final run).
- **Honesty note:** this step was designed after all failures of the previous best setup, including held-out questions, had been read. The rewrite instructions are general (no question-specific content) and were frozen before scoring.
- **Cost:** rewriting all 150 questions ~Rp400 (cached); the answer run ~Rp2,000.
- **Decision:** keep **version A**. New best: **hit@5 0.687, correct answers 0.640** (start of project: 0.353 and 0.393).
- **Runs:** `results/runs/20261207-233237_rewrite_a_referenced` (pages), `results/runs/20261208-000724_rewrite_b_referenced` (pages), `results/runs/20261208-004322_rewrite_a_referenced` (pages + answers)

## exp5: Question rewriting
- **Problem:** wording mismatch, the largest real cause (4 of 11 practice misses). Ratio questions use analyst words ("quick ratio"); the page with the numbers is a table that never uses them.
- **Change:** before searching, an LLM rewrites the question into the items it needs, e.g. "Is 3M's quick ratio healthy?" → "3M balance sheet: cash, marketable securities, receivables, current liabilities".
- **Goal:** ratio questions (3M, AMCOR, Verizon) find their balance sheets.
- **How we know it worked:** hit@5 goes up, especially for domain-relevant questions (currently 0.16).
- **Note:** needs the Anthropic API key.
- **Result:** _pending_
