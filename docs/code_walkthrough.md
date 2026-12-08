# Code walkthrough: one question's journey

We follow one real question through the code, in the order it runs, with the real values at each step:

> **"What is the FY2018 capital expenditure amount (in USD millions) for 3M? Give a response to the
> question by relying on the details shown in the cash flow statement."**
> Correct answer: **$1,577 million** (3M's 2018 10-K, cash flow statement, PDF page 60).

Each step: **where** (file + function), **what it does**, **in → out** (real values), the **key lines**,
and **syntax notes** for anything less common. Exercises for quizzes: [pop_quiz.md](pop_quiz.md).

```
0. API starts         api/main.py lifespan()        load models + Pinecone once
1. Request arrives    api/main.py ask()             POST /ask → AskRequest
                      api/service.py RagService.ask()   orchestrates steps 2–8
2. Filter             src/retrieve.py build_filter()    company 3M, reports 2017–2020
3. Search text        src/retrieve.py search_texts()    LLM rewrite of the question
4. Search             src/retrieve.py retrieve()        100 candidates from Pinecone
5. Rerank + merge     src/retrieve.py _rerank()         re-score, merge rankings
6. One per page       src/retrieve.py retrieve()        top 10 pages
7. Answer             src/generate.py generate()        LLM answers from the top 5
8. Grade              src/grade.py grade()              correct? (benchmark questions only)
9. Response           api/service.py RagService.ask()   build the JSON
10. Page image        api/main.py page_image()          PNG with "1,577" highlighted
```

---

## Step 0: the API starts (once)

**Where:** [api/main.py](../api/main.py) `lifespan()` → [api/service.py](../api/service.py) `RagService.__init__()`, `load()` → [src/index.py](../src/index.py) `vector_store()`, `embeddings()`

**What:** before any question arrives, load the 150 benchmark questions, connect to Pinecone and load the
embedding model, so the first question doesn't wait for that.

```python
@asynccontextmanager
async def lifespan(app: FastAPI):
    global service
    service = RagService()          # loads questions + reference answers
    service.load("final")           # config + Pinecone + embedding model
    yield                           # ← the API runs here, answering requests
```

**Syntax notes**
- **`@asynccontextmanager` + `yield`:** the code *before* `yield` runs at startup, the code *after* it (none
  here) at shutdown. FastAPI calls this through `FastAPI(lifespan=lifespan)`.
- **`global service`:** lets the function assign the module-level variable `service`, instead of creating a
  local one. The endpoints then use that shared `service`.
- **`@cache`** on `embeddings()`: the function remembers its result per argument, so the embedding model
  loads once even if called many times.
  ```python
  @cache
  def embeddings(model): ...   # 1st call: loads (seconds); next calls with the same model: instant
  ```

---

## Step 1: the request arrives

**Where:** [api/main.py](../api/main.py) `ask()` → [api/service.py](../api/service.py) `RagService.ask()`

**In:** HTTP `POST /ask` with JSON `{"qid": "financebench_id_03029"}`
**Out:** a call to `service.ask(question, setup="final", qid="financebench_id_03029")`

```python
@app.post("/ask", response_model=AskResponse)
def ask(req: AskRequest) -> AskResponse:
    return service.ask(req.question, setup=req.setup, qid=req.qid)
```

FastAPI reads the JSON into an `AskRequest` object and checks it: `question` or `qid` must be given (else
error 422). `RagService.ask()` then looks up the benchmark question and runs steps 2–8 inside
`with self._lock:`, so only one question is processed at a time.

**Syntax notes**
- **`@app.post("/ask", ...)`:** a decorator that registers the function as the handler for `POST /ask`.
- **Type hint `req: AskRequest`:** FastAPI uses it to parse and validate the JSON body automatically.
- **Pydantic `@model_validator(mode="after")`** (in [api/schemas.py](../api/schemas.py)): a check that runs
  after all fields are filled, for rules involving several fields ("question or qid").
- **`with self._lock:`** (`threading.Lock`): only one request can be inside the block at a time; others wait.
- **`str | None`:** "a string, or None" (Python 3.10+ syntax for optional values).

---

## Step 2: the filter (company + years)

**Where:** [src/retrieve.py](../src/retrieve.py) `build_filter()` → [src/query_filter.py](../src/query_filter.py)
`company_year_filter()`, `find_companies()`, `find_years()`, `year_range()`

**In:** the original question
**Out:**
```
find_companies → ['3M']            find_years → [2018]            year_range → (2017, 2020)
build_filter   → {"$and": [{"in_benchmark": {"$eq": true}},
                           {"company": {"$in": ["3M"]}},
                           {"year": {"$gte": 2017, "$lte": 2020}}]}
```
This dict is a **Pinecone filter**: only chunks whose labels match are searched in step 4.

`find_companies()` checks every name in [configs/companies.yaml](../configs/companies.yaml) against the
question with a regular expression that only matches whole words ("AMD" must not match inside "AMDOCS").

**Syntax notes**
- **`@cache` on `companies()`:** the YAML file is read once, then reused.
- **Regex `(?<![A-Za-z0-9$])3M(?![A-Za-z0-9])`:** `(?<!…)` = "not preceded by", `(?!…)` = "not followed by".
  So "3M" matches in "for 3M?" but not in "$3m" or "33M".
- **`sorted(key for key, c in companies().items() if …)`:** a generator expression filtered by `if`, sorted.
- **`-> tuple[int, int] | None`:** the return type: a pair of ints, or None.

---

## Step 3: the search text (LLM rewrite)

**Where:** [src/retrieve.py](../src/retrieve.py) `search_texts()` → [src/query_rewrite.py](../src/query_rewrite.py)
`rewrite()` → [src/llm.py](../src/llm.py) `chat()`

**In:** the original question
**Out:**
```json
{"search": ["3M fiscal 2018 cash flow statement purchases of property, plant and equipment capital expenditures"],
 "rerank": "3M fiscal 2018 cash flow statement purchases of property, plant and equipment capital expenditures",
 "rewrite": {"statements": ["cash flow statement"],
             "line_items": ["Purchases of property, plant and equipment"], "search_query": "…"}}
```

`rewrite()` first checks its cache file (`indexes/rewrites/…jsonl`); only if this question was never
rewritten does it call the LLM. The key is a hash of the prompt version + question, so changing the
prompt (`PROMPT_VERSION`) automatically ignores old rewrites.

**Syntax notes**
- **`hashlib.sha1(text.encode()).hexdigest()`:** turns any text into a fixed 40-character fingerprint,
  used as a short, safe cache key.
- **`re.search(r"\{.*\}", reply, re.S)`:** find the JSON object in the reply; `re.S` lets `.` also match
  line breaks, since the JSON can span lines.
- **`try: … except json.JSONDecodeError: …`:** if the reply isn't valid JSON, fall back instead of crashing.

---

## Step 4: search (100 candidates)

**Where:** [src/retrieve.py](../src/retrieve.py) `retrieve()` → inner function `dense_search()` →
LangChain's `store.similarity_search_with_score()` → [src/index.py](../src/index.py) `chunk_from_metadata()`

**What:** the rewrite is turned into 384 numbers (bge-small), Pinecone compares them with every chunk that
passes the filter, and returns the 100 closest. Each result becomes our own `Chunk` object.

```python
def dense_search(k: int, extra_filter: dict | None = None) -> list[tuple]:
    f = _with(flt, extra_filter) if extra_filter else flt
    return [(chunk_from_metadata(doc.id, doc.page_content, doc.metadata), float(s), None)
            for doc, s in store.similarity_search_with_score(query, k=k, filter=f)]
```

**Syntax notes**
- **Nested function (a closure):** `dense_search` is defined *inside* `retrieve()`, so it can use
  `store`, `query` and `flt` from `retrieve()` without passing them as arguments.
- **`x if condition else y`:** a one-line if/else that produces a value.
- **List comprehension `[… for doc, s in results]`:** builds a list from a loop; `doc, s` unpacks each pair.
- **`@dataclass`** (in [src/schema.py](../src/schema.py)): `Chunk`, `Question`, `Answer` are dataclasses:
  Python writes their `__init__` from the field list, so `Chunk(chunk_id=…, doc_name=…, …)` just works.

---

## Step 5: rerank and merge

**Where:** [src/retrieve.py](../src/retrieve.py) `_rerank()` → `_rerank_scores()` → `_cross_encoder()`

**What:** the reranker reads the rewrite together with each of the 100 chunks and scores the fit (0–1).
Then each chunk gets `1/(60 + search rank) + 1/(60 + reranker rank)`, and they're sorted by that.

**Out** (top of the list, real values):

| Chunk | Search rank | Reranker rank (score) | Merged score |
|---|---|---|---|
| 3M_2018_10K page 39 | 2 | 1 (0.9969) | 1/62 + 1/61 = 0.0325 |
| 3M_2018_10K page 47 | 1 | 3 (0.9831) | 1/61 + 1/63 = 0.0323 |
| **3M_2018_10K page 60 (gold)** | 4 | 2 (0.9855) | 1/64 + 1/62 = 0.0318 |

```python
by_reranker = sorted(range(len(candidates)), key=lambda i: (-scores[i], candidates[i][0].chunk_id))
rr_rank = {i: r for r, i in enumerate(by_reranker, 1)}
final = 1 / (rrf_k + rr_rank[i]) + 1 / (rrf_k + i + 1)
```

Reranker scores are cached per (text, chunk) in `indexes/rerank_scores/`, so reruns don't recompute them.

**Syntax notes**
- **`sorted(…, key=lambda i: (-scores[i], …))`:** `lambda` is a tiny unnamed function; sorting by a tuple
  sorts by the first item, then the second for ties. The minus sign sorts highest score first.
- **`enumerate(items, 1)`:** loop with a counter starting at 1: `(1, first), (2, second), …`
- **Dict comprehension `{i: r for r, i in …}`:** builds a dict in one line (here: candidate → its rank).
- **`@cache` on `_cross_encoder()`:** the ~1 GB reranker model loads once.
- **`{**(d or {}), "before_rerank": i + 1}`:** `**` copies all keys of dict `d` into the new dict (`d or {}`
  uses an empty dict if `d` is None), then adds more keys.

---

## Step 6: one chunk per page → top 10

**Where:** [src/retrieve.py](../src/retrieve.py) end of `retrieve()`

```python
out, seen = [], set()
for chunk, score, detail in candidates:
    page = (chunk.doc_name, tuple(chunk.pages))
    if per_page and page in seen:
        continue                       # this page is already in the list: skip
    seen.add(page)
    out.append(Retrieved(chunk=chunk, score=score, rank=len(out) + 1, detail=detail))
    if len(out) == r["top_k"]:
        break
```

**Out:** the top 10 pages; the gold page (60) is at **#3**.

**Syntax notes**
- **`set()` and `in`:** a set answers "have I seen this?" instantly, even with thousands of items.
- **`tuple(chunk.pages)`:** lists can't go in a set (they can change); tuples can.
- **`continue` / `break`:** skip to the next loop round / leave the loop.

---

## Step 7: the answer

**Where:** [src/generate.py](../src/generate.py) `generate()` → `format_excerpts()` →
[src/llm.py](../src/llm.py) `chat()` → `generate._parse()`

**What:** the top 5 chunks are numbered and labelled (`[1] 3M_2018_10K, page 39 …`) and sent with the
**original** question and the instructions (`SYSTEM`). The LLM must reply with JSON.

**Real reply:**
```json
{"answer": "FY2018 capital expenditure was $1,577 million, shown in the cash flow statement as
            purchases of property, plant and equipment (PP&E).",
 "final_value": 1577.0, "used_excerpts": [3], "found": true}
```
`used_excerpts: [3]` → excerpt 3 = page 60, so the answer **cites page 60**.

Inside `chat()`: `_wait_turn()` keeps 3.2 s between calls (the gateway allows 20 per minute), errors 429/5xx
are retried with growing waits, and `_record()` adds the tokens and cost to `USAGE`.

**Syntax notes**
- **`"\n\n---\n\n".join(parts)`:** glue a list of strings with a separator between them.
- **`for attempt in range(RETRIES): … continue`** inside `try/except`: a retry loop.
- **`getattr(e, "status_code", None)`:** read an attribute if it exists, else None (not every error has one).

---

## Step 8: the grade (benchmark questions only)

**Where:** [src/grade.py](../src/grade.py) `grade()` → `reference_number()`, `_numeric_close()`

**What:** the reference "$1577.00" is a plain number, so it's compared in code, no LLM:
```
reference_number("$1577.00") → 1577.0
tolerance = max(1% of 1577, 0.01) = 15.77
|1577.0 − 1577.0| = 0 ≤ 15.77 → correct ✔
```
Text references (e.g. "Yes, the gain on … JV transaction") go to the LLM judge instead.

**Syntax notes**
- **`10 ** -_decimals(reference)`:** `**` is "to the power of": `10 ** -2` = 0.01.
- **`any(… for c in candidates)`:** True if at least one item satisfies the condition.

---

## Step 9: the response

**Where:** [api/service.py](../api/service.py) end of `RagService.ask()`, inner function `page()`

**What:** each top page becomes a `Page` (report, 1-indexed page, text, ranks, cited?, gold?), and for cited
pages the answer's number is looked up in the text to make the highlight link:
```
value_variants(1577.0) → ["1,577", "1577", "1,577.0", "1,577.00", "1577.00"]
contains_value(page 60 text, "1,577") → True    (a whole number: "(1,577)" counts, "21,577" wouldn't)
→ image_url "/pages/3M_2018_10K/60.png?highlight=1%2C577"
```
Everything is packed into an `AskResponse`, which FastAPI turns into JSON.

**Syntax notes**
- **`next((v for v in variants if contains_value(c.text, v)), None)`:** the first variant found in the
  text as a whole number, or None.
- **Fixed after code review:** non-finite numbers (`inf`, `nan`) and values with fewer than 3 digits give no
  variants (a "7" would match everywhere), and a 404 is only returned for a truly unknown question id
  (`except UnknownQuestion:` instead of catching every `KeyError`).
- **`f"{n:,}"`:** format with thousands separators: 1577 → "1,577". `f"{v:.2f}"` → 2 decimals.
- **`quote("1,577")`** → `"1%2C577"`: makes text safe inside a URL.
- **`set(c.pages) & set(q.gold_pages)`:** `&` = items in both sets (non-empty means "it's a gold page").

---

## Step 10: the page image

**Where:** [api/main.py](../api/main.py) `page_image()` → [api/pages.py](../api/pages.py) `render_page()`

**What:** the UI loads `/pages/3M_2018_10K/60.png?highlight=1%2C577`. `render_page()` checks the report name
is real (so nobody can read other files), opens the PDF, goes through the page's words
(`page.get_text("words")`, each with its position), and adds a yellow highlight **in memory only** on every
word that equals "1,577" once brackets and `$` are stripped. Then it renders a PNG at 2× resolution.
Plain pages are cached on disk; highlighted ones in memory (`@lru_cache(maxsize=128)`).

**Syntax notes**
- **`raise FileNotFoundError(doc_name)`** in `render_page()` + `except FileNotFoundError: raise HTTPException(404, …)`
  in the endpoint: the helper raises a normal Python error, the API layer turns it into an HTTP error.
- **`with pymupdf.open(path) as pdf:`:** the file is closed automatically when the block ends, even after an error.
- **`pathlib` paths:** `CACHE / "page_images" / "x.png"`: `/` joins path parts.
- **`@lru_cache(maxsize=128)`:** like `@cache`, but keeps only the 128 most recently used results and drops
  the oldest. Used for highlighted images, so random `highlight` values can't use unlimited memory.
- **Atomic write:** write to `x.png.<pid>.tmp`, then `os.replace(tmp, path)`. The swap happens in one step, so
  another request never reads a half-written image.
