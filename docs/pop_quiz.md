# Pop quiz

Short questions on the code, for opening a session or closing the day. Try to answer before opening the
answer. Based on [code_walkthrough.md](code_walkthrough.md); new questions are added as new code is written.

## Flow

**1. A user sends `POST /ask`. Name, in order, the functions the question passes through until the answer
is written.**
<details><summary>Answer</summary>

`main.ask()` → `RagService.ask()` → `build_filter()` (→ `company_year_filter()`) → `search_texts()`
(→ `rewrite()`) → `retrieve()` (→ `dense_search()`, `_rerank()`) → `generate()` (→ `chat()`) → `grade()`
for benchmark questions.
</details>

**2. Which text does each step use: the original question, the cleaned question, or the rewrite?
(a) the filter, (b) Pinecone search, (c) the reranker, (d) the LLM answer**
<details><summary>Answer</summary>

(a) original, (b) rewrite, (c) rewrite, (d) original. The filter needs the company name as written; the
answer step needs the question's format instructions ("answer in USD millions").
</details>

**3. Why does the API load the models in `lifespan()` instead of inside `ask()`?**
<details><summary>Answer</summary>

So they load once at startup, not on every question (seconds each time, and ~1 GB for the reranker).
</details>

## Functions

**4. What does `find_years("What is the FY2017 - FY2019 3 year average…")` return, and what does
`year_range()` make of it?**
<details><summary>Answer</summary>

`[2017, 2019]` → `(2016, 2021)`: one year before the earliest, two after the latest.
</details>

**5. A chunk has search rank 4 and reranker rank 2. What is its merged score? Is it above or below a chunk
with search rank 2 and reranker rank 1?**
<details><summary>Answer</summary>

1/64 + 1/62 = 0.0318; the other is 1/62 + 1/61 = 0.0325, so it's below (that's 3M's page 60 vs page 39).
</details>

**6. The reference is "0.66" and the model says 0.67. Correct or not? Why?**
<details><summary>Answer</summary>

Correct: the tolerance is max(1% of 0.66, one unit of the last decimal = 0.01) = 0.01, and |0.67 − 0.66| = 0.01.
</details>

**7. Why does `render_page()` refuse `"../../.env"` as a report name?**
<details><summary>Answer</summary>

It only accepts names matching `^[A-Za-z0-9_\-]+$` that are real PDFs in `data/pdfs`, so a request can't
read other files on the server.
</details>

## Syntax

**8. What does `@cache` do, and where do we use it? Why there?**
<details><summary>Answer</summary>

It remembers a function's result per argument, so later calls return instantly. Used on `embeddings()`,
`_cross_encoder()`, `chat_model()`, `companies()`: loading models or files once.
</details>

**9. What does this return? `next((v for v in ["1,577", "1577"] if v in "Total $ 1,577"), None)`**
<details><summary>Answer</summary>

`"1,577"`: the first item that appears in the text. If none did, `None`.
</details>

**10. What's the difference between `[x for x in items]` and `{x: len(x) for x in items}`?**
<details><summary>Answer</summary>

The first builds a list; the second a dict (key → value), here each item → its length.
</details>

**11. In `lifespan()`, what runs before `yield`, and when does the code after `yield` run?**
<details><summary>Answer</summary>

Before `yield`: startup (load questions, models, Pinecone). After `yield`: shutdown, when the server stops.
</details>

**12. Why does `retrieve()` store `tuple(chunk.pages)` in the `seen` set instead of `chunk.pages`?**
<details><summary>Answer</summary>

`chunk.pages` is a list, and lists can't go in a set (they can change); tuples can.
</details>

**12b. What's the difference between `@cache` and `@lru_cache(maxsize=128)`? Why does `render_page()` use
the second for highlighted images?**
<details><summary>Answer</summary>

`@cache` keeps every result forever; `@lru_cache(maxsize=128)` keeps only the 128 most recently used and drops
the oldest. Anyone can request any `highlight` text, so an unlimited cache could be filled on purpose.
</details>

**12c. Why does `render_page()` write to a `.tmp` file and then call `os.replace()`, instead of writing the
PNG directly?**
<details><summary>Answer</summary>

So two requests at the same moment can't read a half-written file: `os.replace()` swaps the complete file in
one step.
</details>

## Try it (5 minutes each)

**13.** In a Python shell: `from src.query_filter import find_companies; find_companies("Did JnJ grow?")`.
Predict first.

**14.** Set `top_k: 3` in a copy of `configs/rewrite_a.yaml`, run `scripts/ask.py --config <copy>` on a
practice question. What changes?

**15.** Put a breakpoint on the first line of `generate()` in VS Code, run `scripts/ask.py` in debug mode,
and look at `context` before the LLM is called.
