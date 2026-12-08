# Talking points

Notes for presenting the project (interviews, presentations). Numbers are from
[experiments.md](experiments.md). Final results: hit@5 **0.353 → 0.687**, correct answers
**0.393 → 0.640**. Last updated 2026-12-08. The README is the polished version of section 1.

---

## 1. The story

> **Goal:** find out which design choices improve retrieval and answers on FinanceBench (150 expert
> questions over 10-K/10-Q reports).
>
> **Baseline:** plain embedding search found the correct page in the top 5 for **35%** of questions,
> and **39%** of answers were correct.
>
> **What helped:**
>
> | Change | hit@5 | Why it helped |
> |---|---|---|
> | Company/year filter | 0.353 → 0.433 | Stops search returning other companies' or other years' reports |
> | One chunk per page | → 0.460 | Stops one page filling several of the 5 slots |
> | Question cleaning | → 0.500 | Removes answer-format instructions that pulled search to wrong pages |
> | Reranker merged with search | → 0.540 | Rescues buried text pages; the search ranking protects tables |
> | LLM rewrites the question into filing terms | → **0.687** | Fixes wording mismatch ("quick ratio" → balance-sheet line items) |
>
> **What didn't help, and why:**
> - **Hybrid search (keyword + embeddings) made it worse (0.287):** keyword search matched
>   instruction words and narrative text, not the number tables that hold most answers.
> - **Table-aware chunking, tried three ways, gave no gain:** with this embedding model, table-shaped
>   text doesn't match questions better than plain text.
> - **A reranker on its own gave 19 fixed, 32 broken:** it rescued text answers but pushed down
>   number-heavy table pages. Merged with the search ranking, it helped.
>
> **Answer accuracy:** 0.393 → **0.640**; single-figure questions 90% correct. When the gold page is in
> the top 5, 78% of answers are correct; the model says "not found" rather than guessing.
>
> **What still fails:** specific facts deep in the notes, calculations needing two statements, and
> quarterly/press-release questions; about 12 of the 54 failures are definition differences, judgement
> calls or questions that name no company.

This is a complete story at any final score, because it explains cause and effect.

---

## 2. Keeping it manageable

- **Chase a clear story, not a target score.** Baseline → what helped → what didn't → what still
  fails, and why.
- **Answers matter more than squeezing search further.** Pushing hit@5 from 0.50 to 0.53 barely
  changes the story. Adding answer accuracy adds a new finding: how many page "misses" still get a
  correct answer because the answer was on another page.
- **Keep the scope:**

  | Keep | Skip or make optional |
  |---|---|
  | Answers + grading | A full agent with many rounds and memory |
  | 1–2 LLM steps aimed at measured failures (question rewriting, sub-questions) | More search tricks without evidence they target real failures |
  | Test on all 368 reports | Switching from PDFs to SEC web pages |
  | README + error analysis + small demo | A polished web app |

---

## 3. Interview questions and answers

Every answer below is based on something actually measured in this project.

**"Walk me through your project."**
> I built a RAG system over 10-K filings and evaluated it on FinanceBench, which has expert questions
> with labelled source pages. I treated it as an experiment: measure a baseline, change one thing at a
> time, compare question by question. Retrieval went from 35% to 69% of questions with the correct
> page in the top 5, and correct answers from 39% to 64%. The biggest gains came from a company/year
> filter and from having an LLM rewrite the question into the words filings use. I also documented
> several ideas that didn't work and why.

**"What didn't work?"**
> Hybrid search made things worse, which surprised me. I dug in and found keyword search ranked the
> correct page in the top 5 for only 1 of 50 single-figure questions. Those questions contain template
> instructions like "answer in USD millions", and keyword search matched those words in narrative
> text, while the answers were in number tables with few words. One hand-picked example had suggested
> a big gain, which taught me not to trust single examples.

**"Why not just use a reranker? Everyone does."**
> I tried one. It fixed 19 questions but broke 32. The broken questions' source pages were much more
> number-heavy (median 30% of words are numbers, vs 17% for the fixed ones), so a general-purpose
> reranker trained on ordinary text undervalued financial tables. Merging its ranking with the
> original search ranking instead of replacing it fixed that: 0.413 alone vs 0.540 merged, better than
> without a reranker (0.500).

**"How did you avoid overfitting to your test set?"**
> I split the questions into 21 practice questions I could inspect freely and 129 held-out ones I only
> looked at as counts. Rules like the question cleaning were written from practice questions only.
> When I tried a variant after seeing results, I reported it as a sensitivity check, not as my result.
> Later I did read all failures, including held-out ones, and I say so in the README: the last step
> (LLM rewriting) was designed after that, with general instructions frozen before scoring.

**"Is 64% good?"**
> On its own the number means little: FinanceBench is designed to be hard, and the author of a public
> agentic system reports 71–75% on a subset with a different setup. What matters is the gain over the
> baseline (39% → 64%) and understanding the rest. About 12 of my 54 failures are definition
> differences, judgement calls or questions that name no company, so the realistic ceiling for this
> design is around 70–75%.

**"What would you do next / in production?"**
> Sub-questions: split a calculation that needs two statements into one search per statement; that
> targets about 16 remaining failures. Then a test on the full 368-filing collection, and a
> long-context baseline to see how much retrieval still loses. In production I'd drop the rule-based
> cleaning entirely: the LLM rewrite does the same job for any phrasing.

**"What was the hardest part?"**
> Tables. They hold most answers, but every approach I tried to make them easier to find
> (table-aware chunking, separate table search, reranking) didn't improve retrieval. Understanding why
> was the most interesting part of the project.
