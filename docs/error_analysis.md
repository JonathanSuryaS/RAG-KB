# Error analysis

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
