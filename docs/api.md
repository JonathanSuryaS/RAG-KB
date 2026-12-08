# API reference

The FastAPI backend in [api/](../api/) exposes the RAG pipeline as a web service. It runs the same
`src/` code as the scoring runs, so its answers match the reported results (0.640 correct on FinanceBench).
How a request flows through the code: [code_walkthrough.md](code_walkthrough.md).

## Run it

```bash
uv pip install -e ".[api]"
.venv/bin/uvicorn api.main:app --port 8000
```

- **Interactive docs:** http://localhost:8000/docs: every endpoint, with "Try it out" buttons.
- **Needs** `.env` with `PINECONE_API_KEY`, `LLM_API_KEY`, `LLM_BASE_URL`, and the PDFs in `data/pdfs/`
  (for page images).
- **Startup** takes ~10–30 s: it connects to Pinecone and loads the embedding model before accepting
  requests. `GET /health` returns `"ok"` once ready.
- **Browser access** from another port (a web UI) is allowed for `http://localhost:3000` and
  `http://localhost:8501`; change with the `ALLOWED_ORIGINS` environment variable (comma-separated).

## Endpoints

| Method | Path | Returns |
|---|---|---|
| GET | `/health` | `{"status": "ok"}` once the models are loaded |
| POST | `/ask` | An answer with cited pages and the pipeline trace (+ grade for benchmark questions) |
| GET | `/questions` | The 150 FinanceBench questions |
| GET | `/companies` | Companies and reports the search covers |
| GET | `/pages/{doc_name}/{page}.png` | A PDF page as a PNG image, optionally with a value highlighted |

---

### POST /ask

Ask your own question, or a FinanceBench question by id.

**Request body**

| Field | Type | Default | Description |
|---|---|---|---|
| `question` | string | – | Your question. Name the company and fiscal year so the filter can pick the right report. Required unless `qid` is given. |
| `qid` | string | – | A FinanceBench question id (see `/questions`). Adds the reference answer, gold page and grade; `question` is then ignored. |
| `setup` | `"final"` \| `"before_rewrite"` \| `"baseline"` | `"final"` | Pipeline version: final (LLM rewrite + reranker, 0.640), before rewriting (0.520), baseline (0.393). |

**Examples**

```bash
# your own question
curl -X POST localhost:8000/ask -H "Content-Type: application/json" \
     -d '{"question": "What were Nike total revenues in fiscal 2023?"}'

# a FinanceBench question, with grading
curl -X POST localhost:8000/ask -H "Content-Type: application/json" \
     -d '{"qid": "financebench_id_03029"}'

# the same question with the baseline pipeline, for comparison
curl -X POST localhost:8000/ask -H "Content-Type: application/json" \
     -d '{"qid": "financebench_id_03029", "setup": "baseline"}'
```

**Response** (real, shortened: `text` fields cut, 2 of 5 top pages shown)

```json
{
  "question": "What is the FY2018 capital expenditure amount (in USD millions) for 3M? Give a response ...",
  "setup": "final",
  "answer": "FY2018 capital expenditure, shown as purchases of property, plant and equipment in the cash flow statement, was $1,577 million.",
  "final_value": 1577.0,
  "found": true,
  "cited_pages": [
    {"doc_name": "3M_2018_10K", "page": 60,
     "image_url": "/pages/3M_2018_10K/60.png?highlight=1%2C577",
     "text": "Table of Contents 3M Company and Subsidiaries Consolidated Statement of Cash Flows ...",
     "rank": 3, "search_rank": 4, "reranker_rank": 2, "cited": true, "is_gold": true}
  ],
  "trace": {
    "companies": ["3M"],
    "years": [2018],
    "report_years_allowed": [2017, 2020],
    "search_text": ["3M fiscal 2018 cash flow statement purchases of property, plant and equipment capital expenditures"],
    "rewrite": {"statements": ["cash flow statement"],
                "line_items": ["Purchases of property, plant and equipment"],
                "search_query": "3M fiscal 2018 cash flow statement purchases of property, plant and equipment capital expenditures"},
    "top_pages": [
      {"doc_name": "3M_2018_10K", "page": 39, "image_url": "/pages/3M_2018_10K/39.png", "text": "...",
       "rank": 1, "search_rank": 2, "reranker_rank": 1, "cited": false, "is_gold": false},
      {"doc_name": "3M_2018_10K", "page": 60, "image_url": "/pages/3M_2018_10K/60.png?highlight=1%2C577", "text": "...",
       "rank": 3, "search_rank": 4, "reranker_rank": 2, "cited": true, "is_gold": true}
    ],
    "seconds_search": 4.54,
    "seconds_answer": 3.65
  },
  "grade": {
    "reference": "$1577.00", "correct": true, "verdict": "correct", "method": "numeric",
    "reason": "predicted 1577.0 vs reference 1577.0",
    "gold_pages": [60], "gold_doc": "3M_2018_10K"
  },
  "cost": {"llm_calls": 1, "idr": 10.3}
}
```

**Response fields**

| Field | Meaning |
|---|---|
| `answer` | The answer, from the cited pages only |
| `final_value` | The main number in the unit asked for; `null` for text answers |
| `found` | `false` if the model said the pages don't contain the answer (it says so instead of guessing) |
| `cited_pages` | The pages the model used. `image_url` highlights the answer's number when it appears on the page as a whole number (values with fewer than 3 digits are not highlighted) |
| `trace.companies`, `years`, `report_years_allowed` | What the filter read from the question, and which report years it searched |
| `trace.search_text` | The text actually searched (the LLM rewrite in the final setup) |
| `trace.top_pages` | The 5 pages given to the model, with their rank before (`search_rank`) and after the reranker (`reranker_rank`) |
| `grade` | Benchmark questions only: reference answer, verdict (`correct` / `partially_correct` / `incorrect`), how it was graded (`numeric` = compared in code, `judge` = LLM judge) |
| `cost` | LLM calls and approximate cost in IDR for this request |
| `page` (in pages) | 1-indexed, as in a PDF viewer |

**Errors**

| Status | When | Body |
|---|---|---|
| 404 | Unknown `qid` | `{"detail": "Unknown FinanceBench question id: nope"}` |
| 422 | No question (or under 3 characters) and no `qid` | `{"detail": [{"msg": "Value error, give a question (at least 3 characters) or a FinanceBench qid", ...}]}` |

**Timing and cost:** ~8–20 s and ~Rp10–15 per request (1 LLM call for the answer, plus 1 for the rewrite
of a new question and 1 for the judge on text benchmark answers). Requests are answered one at a time.

---

### GET /questions

The 150 FinanceBench questions, for a picker.

```json
[{"qid": "financebench_id_00499", "question": "Is 3M a capital-intensive business based on FY2022 data?",
  "company": "3M", "type": "analyst-style", "doc_name": "3M_2022_10K"}, ...]
```
`type` is `single-figure`, `analyst-style` or `expert-written`.

### GET /companies

The 32 companies and 84 reports the search covers. Questions about other companies or years return
"not found".

```json
[{"company": "3M", "reports": [
   {"doc_name": "3M_2018_10K", "year": 2018, "type": "10K"},
   {"doc_name": "3M_2022_10K", "year": 2022, "type": "10K"},
   {"doc_name": "3M_2023Q2_10Q", "year": 2023, "type": "10Q"}]}, ...]
```

### GET /pages/{doc_name}/{page}.png

A PDF page rendered as a PNG (2× resolution), e.g.
http://localhost:8000/pages/3M_2018_10K/60.png?highlight=1%2C577

| Parameter | Description |
|---|---|
| `doc_name` | A report name, e.g. `3M_2018_10K` (from `/companies` or an `/ask` response) |
| `page` | 1-indexed page number |
| `highlight` (optional) | A number to highlight in yellow, e.g. `1,577` (URL-encoded: `1%2C577`); max 40 characters. Matches **whole numbers** only: `1,577` marks "(1,577)" but not "21,577" |

Errors: 404 for an unknown report or a page that doesn't exist. Only real report names are accepted, so
the endpoint can't be used to read other files. Plain pages are cached on disk; highlighted pages are kept
in a small in-memory cache (128 most recent), so arbitrary `highlight` values can't fill the disk.

---

## Not yet included (see [architecture.md](architecture.md))

- Guardrails for public use: rate limiting, a daily spending cap, an API key (step 5)
- Streaming answers (step 2, if the UI needs it)
- Tracing of each request (step 6)
