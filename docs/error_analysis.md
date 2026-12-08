# Error analysis

## Final summary (final setup, `configs/rewrite_a.yaml`)

**96 of 150 answers correct (0.640); the gold page is in the top 5 for 103 (0.687).**
All 150 results, one by one: [results_rewrite_a.md](results_rewrite_a.md).

### Where the 54 failures happen

```
150 questions
 ├─ 96 correct
 └─ 54 not correct
     ├─ search did NOT find the gold page (31)
     │    ├─ A: model said "not found"        25
     │    └─ B: model answered, but wrong      6
     └─ search DID find the gold page (23)
          ├─ C: model still said "not found"   5   (usually a second statement was missing)
          └─ D: model answered, but wrong     18   (7 definition differences, 6 incomplete,
                                                    3 calculation/reading mistakes, 2 judgement calls)
```

Where the gold page ends up (top 100 list): top 5 for 103, rank 6–10 for 13, rank 11–100 for 28,
not in the top 100 for 6. Lenient hit@5 (a top-5 page from the same company contains the answer's
number): 0.713 vs strict 0.687.

### What kinds of questions still fail

| Kind | ~Count | Example | Why it's hard | Fixable? |
|---|---|---|---|---|
| Calculations needing two statements | 10 | Inventory turnover (income statement + balance sheet) | One search finds one statement well; the other is missing | Yes: sub-questions |
| Specific facts in the notes | 12 | American Express's main geographies; AMCOR's acquisitions | A few sentences in a 150-page report; the rewrite can name the section, not the paragraph | Hard |
| Quarterly reports and press releases | 9 | JPMorgan segment results for one quarter (4 JPM questions) | Near-identical quarters and annual reports compete | Possibly: document-type boost |
| Definition differences | 7 | Quick ratio 0.85 (cash + receivables) vs reference 0.96; PayPal working capital | The right page was found; the reference uses another definition | No: benchmark ambiguity |
| Incomplete answers | 6 | 1 of 2 Best Buy acquisitions; 1 of 2 PepsiCo credit agreements | The answer is spread over several places | Partly |
| Genuine model mistakes | 3–5 | "Debt increased from $150,868M to $150,639M" | Misread numbers or direction | Partly: self-check |
| "Explain why" questions | 3 | What drove J&J's gross margin change | Explanation paragraph is far from the numbers, worded differently | Hard |
| Question names no company | 3 | Board nominees with more votes against | The company/year filter can't apply | No |
| Judgement calls | 2 | Verizon quick ratio 0.55: "healthy" or not | Same numbers, different opinion | No |

### How the failures changed over the project

| Stage | Main failure |
|---|---|
| Baseline (0.353 hit@5) | Wrong filing: other companies and years crowd the top 5 |
| After the filter, cleaning and reranker merge (0.540) | Wording mismatch: analyst words vs statement line items |
| Final, after the LLM rewrite (0.687 / 0.640 answers) | Specific facts deep in reports; calculations needing two statements; definition differences |

The sections below are the history of the analysis, in order: the baseline (practice questions only),
miss analysis 2 (after the reranker), and the update after step 3a.

---

## Baseline search: why did it miss?

### What we looked at

- **System:** the baseline. Plain embedding search over the 84 filings.
- **Questions:** the 21 practice questions. 10 were hits and 11 were misses.
- **A miss** means the gold page was not in the top 5 results, so the LLM would never see it.
- We studied the 11 misses. We did not look at the 129 held-out questions.

Results were saved in `results/runs/20261201-225212_exp0_baseline_referenced`.
To view any question yourself, run:

```bash
.venv/bin/python scripts/inspect_question.py <question id>
```

### How we checked each miss

For each miss we asked four questions:

1. Do the top 5 results already contain the answer?
2. Does the gold page use the same words as the question?
3. Is the gold page's text readable, or is its table broken?
4. Why did the other results rank higher?

Then we gave it a label.

### The labels

| Label | What it means |
|---|---|
| **Wrong filing** | Search returned a different company, or the same company in a different year |
| **Wording mismatch** | The gold page has the answer, but in different words from the question |
| **Mixed-topic chunk** | The gold page uses the question's words, but its chunk also covers many other topics |
| **Negative answer** | The answer is "this didn't happen", so no page says it directly |
| **Answer elsewhere** | Not a real miss: another top-5 page also has the answer |
| **Ranked too low** | The gold page was close (rank 6–10) but lost to similar pages |

---

## Results

| # | Question | Main reason |
|---|---|---|
| 1 | Pfizer: what unusual event raised 2019 net income? | Answer elsewhere |
| 2 | 3M: FY2018 capital expenditure | Answer elsewhere |
| 3 | Verizon: is it capital intensive? | Wording mismatch |
| 4 | 3M: quick ratio | Wording mismatch |
| 5 | AMCOR: quick ratio | Wording mismatch |
| 6 | Boeing: who are its main customers? | Wording mismatch |
| 7 | AMD: which segment grew most? | Wrong filing |
| 8 | Adobe: operating cash flow ratio | Wrong filing |
| 9 | J&J: inventory turnover | Wrong filing |
| 10 | Ulta: why did inventories rise? | Mixed-topic chunk |
| 11 | Ulta: any acquisitions? | Negative answer |

### Count

| Main reason | Misses |
|---|---|
| Wording mismatch | 4 |
| Wrong filing | 3 |
| Answer elsewhere | 2 |
| Mixed-topic chunk | 1 |
| Negative answer | 1 |

**Wrong-filing results also showed up in 8 of the 11 misses**, even when they weren't the main reason.

---

## Each miss explained

Page numbers start at 0. Add 1 to find the page in a PDF viewer.

### 1. Pfizer: answer elsewhere
- **Question:** what unusual event raised Pfizer's net income in 2019?
- **Answer:** a one-off gain from the Consumer Healthcare joint venture.
- **What happened:** the gold page (56, income statement) ranked 6th. But the 1st result (page 60, cash flow statement) shows the same gain.
- **So:** the LLM would still see the answer. Not a real miss.
- **Note for experiment 1:** the question says 2019, and the right report is from 2021. That's fine: each annual report also shows the two years before it, so the 2021 report contains 2019's numbers. When we add a year filter, it must still allow later reports (2019 → 2019, 2020 or 2021), or it would hide this one.

### 2. 3M capex: answer elsewhere
- **Question:** 3M's capital expenditure in FY2018. Answer: $1,577 million.
- **What happened:** the gold page (59, cash flow statement) wasn't found. But the 4th result (page 38) shows "$1,577" as total capital spending.
- **Why the gold page lost:** it calls capex "Purchases of property, plant and equipment", which shares no words with "capital expenditure".
- **Also:** 3M repeats the same paragraph in its 2018, 2022 and 2023 reports. Those copies filled 2 of the top 5 spots.

### 3. Verizon: wording mismatch
- **Question:** is Verizon capital intensive in FY2022?
- **Answer:** yes. Total assets ÷ revenue = 379,680 ÷ 136,835 = 2.77.
- **The two numbers are on two different pages:** revenue on page 22, total assets on page 55.
- **What happened:** the top 5 all talk about "capital spending". That sounds like "capital intensive", but none of them has the two numbers.
- **Also:** 3 of the top 5 came from the 2021 report, because it talks about "our 2022 capital program".

### 4. 3M quick ratio: wording mismatch
- **Question:** is 3M's quick ratio healthy in Q2 2023?
- **What's needed:** cash, receivables and current liabilities. All are on the balance sheet (page 4).
- **What happened:** search returned pages that *talk about* liquidity, not the balance sheet that holds the numbers.
- **Also:** 3 of the top 5 were from other 3M reports.

### 5. AMCOR quick ratio: wording mismatch
- **Same pattern as 3M.** The balance sheet (page 51) has every number needed.
- **What happened:** search returned unrelated text: an audit report, legal clauses, risk factors. Most came from the 2020 report.
- **Why:** nothing matched well. All scores were low and close together.

### 6. Boeing: wording mismatch
- **Question:** who are Boeing's main customers in FY2022?
- **Answer:** airlines and the U.S. government (40% of revenue).
- **Where the answer is:** in the risk section (page 13), which says "40% of our revenues were earned pursuant to U.S. government contracts".
- **Why it was missed:** the question says "customers", but the page says "revenues" and "contracts".
- **Also:** the 1st result was Boeing's 2018 report. It mentions airline customers, but it's the wrong year.

### 7. AMD: wrong filing
- **Question:** which AMD segment grew the most from FY21 to FY22?
- **What happened:** 2 of the top 5 were **Corning's** sales tables, and 2 were AMD's **2015** report.
- **Why:** every company has a "sales by segment" table. "AMD" is a small part of the question, so it didn't steer the search.

### 8. Adobe: wrong filing
- **Question:** Adobe's operating cash flow ratio for FY2015.
- **What happened:** none of the top 10 came from Adobe's 2015 report. Results came from Amazon, Netflix, Costco and Adobe 2022.
- **Why:** most of the question is instructions ("You are an investment banker…") and a formula. The company and year are only a few words.

### 9. J&J: wrong filing
- **Question:** J&J's inventory turnover in FY2022.
- **What happened:** all top 5 were from other companies (CVS, Walmart, Amcor, Lockheed Martin).
- **Why:** any page about inventory matched. The company only appears as "JnJ".

### 10. Ulta inventories: mixed-topic chunk
- **Question:** why did Ulta's inventories rise?
- **Answer:** mainly because of 47 new stores.
- **What happened:** the gold page says this almost word for word, but still wasn't in the top 10.
- **Why:** that chunk also covers earnings, cash, share buybacks and forecasts. Mixing many topics weakens the match for any one topic.
- **Also:** the question says "FY2023", but Ulta calls the same period "fiscal 2022".

### 11. Ulta acquisitions: negative answer
- **Question:** what acquisitions did Ulta make in FY2023 and FY2022?
- **Answer:** none.
- **Why it was missed:** no page says "we made no acquisitions". There's nothing for search to find.
- **So:** this question is better judged by answer accuracy than by search scores.

---

## What this means for the experiments

These are only 11 questions, so treat these as hints, not proof.

| Experiment | What it should help with |
|---|---|
| **1. Company/year filter** | The 3 wrong-filing misses (AMD, Adobe, J&J), plus clearing wrong reports out of 5 others |
| **2. Table-aware chunking** | Ratio questions, if table chunks carry their table name (e.g. "Balance Sheet"). Smaller chunks may help mixed-topic cases like Ulta. |
| **3. Hybrid search (BM25)** | Pages that use the question's exact words, like Ulta's "merchandise inventories". Little help for ratio questions. |
| **4. Reranker** | Close calls like Pfizer. It can't help if the gold page isn't in the candidates at all. |

**Two important points:**

1. **The year filter must be loose.** Pfizer's 2019 question is answered by the 2021 report. Ulta's "FY2023" is the company's "fiscal 2022". So filter by "filing year Y to Y+2", or by company only, not "year = Y".
2. **The biggest problem isn't covered yet.** Wording mismatch on calculation questions (4 of 11) isn't targeted by any planned experiment. One idea: rewrite the question into the items it needs before searching. For example, "quick ratio" → "cash, receivables, current liabilities, balance sheet".

---

## Cautions

- **The search score is a bit too harsh.** 2 of the 11 misses had the answer in the top 5 on another page. Counting those, the practice-set hit@5 would be 12/21 instead of 10/21. Answer accuracy will measure this properly later.
- **Some questions need more than one page.** Verizon needs two. Finding just one isn't enough to answer.
- **Labels come from reading the first ~1,200 characters of each chunk**, plus a few text searches. Reading the full chunk could change a label.

---

# Miss analysis 2: current best setup (2026-12-07)

**Setup:** `configs/exp4_rerank_fused.yaml`: company/year filter, question cleaning, 100 candidates
re-scored by a reranker and merged with meaning-search ranking, one chunk per page.
**hit@5 = 0.540** (81 of 150). Script: `python scripts/miss_analysis.py --config configs/exp4_rerank_fused.yaml`
(output saved in `indexes/miss_analysis_exp4_rerank_fused.txt`).

## a) Where the gold page ends up (all 150 questions)

The search was rerun with a longer list (top 100 pages instead of 10). Held-out questions are counted, not read.

| Where the gold page ended up | Questions | metrics-generated | domain-relevant | novel-generated |
|---|---|---|---|---|
| Rank 1–5 (hit) | **81** | 40 | 19 | 22 |
| Rank 6–10 (just missed) | 13 | 5 | 3 | 5 |
| Rank 11–100 (found, ranked low) | **44** | 5 | 20 | 19 |
| Not in the top 100 | 12 | 0 | 8 | 4 |

- **Single-figure questions (metrics-generated) are close to solved at page level:** 40 of 50 in the top 5, 45 in the top 10, none lost.
- **The remaining problem is analyst-style and expert-written questions** (domain-relevant and novel-generated): 39 of the 44 "ranked low" and all 12 "not found".
- **Wrong report:** in 7 questions, no top-5 chunk comes from the gold report.
- **Multi-page questions:** 12 counted as hits are still missing at least one needed page.

## b) Strict vs lenient hit@5

The gold label marks one page, but the answer often appears on several. For the 30 questions whose
answer contains a copied number ≥ 100 (e.g. "$1577.00"), we checked whether that number appears in a
top-5 chunk from the same company.

| Score | Questions | Rate |
|---|---|---|
| Strict hit@5 (gold page in top 5) | 81 | 0.540 |
| Lenient hit@5 (gold page, or the answer number in a top-5 same-company chunk) | 86 | **0.573** |

- **5 "misses" have the answer number in the top 5 anyway.** The true page recall is higher than 0.540.
- This is a lower bound on the gap: only 30 of 150 questions can be checked this way. Calculated
  answers (ratios, percentages) and text answers can't be checked by number. Answer accuracy will
  measure it properly.

## c) The 6 practice questions still missed

Down from 11 misses at baseline (and 21 practice questions in total: 15 hits now).

| Question | Gold rank (of 100) | What the top 5 contains | Main cause |
|---|---|---|---|
| 3M quick ratio, Q2 2023 | 54 | "Financial condition and liquidity" text, from this 10-Q **and** the near-identical paragraph in the 2022 10-K | Wording mismatch: the balance sheet never says "quick ratio" or "liquidity" |
| AMCOR quick ratio, FY2023 vs FY2022 | 31 | Earnings release, company overview, 10-Q overview | Wording mismatch + other documents of the same company (earnings release, 10-Q) |
| Boeing primary customers | 38 | All from the right report: Item 1 business overview (partly answers it: commercial airlines), balance sheet, MD&A, executive bios | Wording mismatch: the key fact is in risk factors as "40% of revenues … U.S. government contracts"; needs 3 gold pages |
| J&J inventory turnover, FY2022 | 37 | J&J 8-K and earnings releases: statements of earnings and sales data | Calculation question: needs inventory (balance sheet) + cost of goods sold. Other J&J documents in the year window win |
| Ulta: why inventories rose | 18 | Ulta's 10-K for the same period, incl. its balance sheet | Same company, same period, other document: the gold is the earnings release. The 10-K's page 40 also states "47 new stores" but did not reach the top 5 |
| Verizon capital intensive | 19 | Narrative about capital investment, 2 chunks from the 2021 10-K | Calculation question (total assets ÷ revenue), needs 2 pages; wording mismatch |

**What changed since the baseline analysis:** fixed along the way: Pfizer (merged reranker),
3M capex (question cleaning), Adobe and AMD (filter + reranker), Ulta acquisitions (merged reranker).
The ones left are the same kinds identified at the start, now without the easy cases.

## What this says about next steps

1. **Wording mismatch on calculation questions is the main remaining cause** (3M, AMCOR, J&J,
   Verizon among practice misses; domain-relevant questions overall). Search finds text that *talks
   about* liquidity or capital; the numbers are in statements that never use those words.
   → **Rewrite the question into statement terms with the LLM** ("quick ratio" → "balance sheet: cash,
   short-term investments, receivables, current liabilities").
2. **Other documents of the same company crowd the top 5** (earnings releases, 8-Ks, 10-Qs, the
   neighbouring year's 10-K). Possible cheap fix to test: prefer the document type the question implies
   (a fiscal-year question → the 10-K; "Q2" → the 10-Q) as a ranking boost, not a hard filter, because
   some gold pages are in earnings releases (Ulta).
3. **Multi-page questions** (12 partly found) → sub-questions, each searched separately.
4. **The gold label undercounts** (lenient 0.573 vs strict 0.540) → answer accuracy is the fair
   end-to-end measure.

---

# Update after step 3a (LLM question rewriting), 2026-12-08

Current best: hit@5 **0.687**, correct answers **0.640** (96 of 150). Full list of all 150 results:
[results_rewrite_a.md](results_rewrite_a.md).

| Remaining failures (54) | Count | Main cause | Possible fix |
|---|---|---|---|
| Search missed → "not found" / wrong (A + B) | 31 | Mostly expert-written questions (19): specific facts deep in a report; 7 need several pages; 7 have the gold page at rank 6–10 | Sub-questions, more pages to the LLM, agent-style search |
| Page found → "not found" (C) | 5 | Calculations needing a second statement (e.g. inventory turnover: income statement + balance sheet) | Sub-questions (one search per statement) |
| Page found → answer differs (D) | 18 | 7 definition differences, 6 incomplete, 3 calculation/reading mistakes, 2 judgement calls | Partly not real errors; sub-questions for incomplete ones; ask the model to check its arithmetic |

**What changed:** wording mismatch on calculation questions (the main cause in miss analysis 2) is largely fixed:
single-figure questions are 49/50 in the top 5 and 45/50 answered correctly. The main remaining problems
are finding specific facts for expert-written questions and calculations that need two statements.
