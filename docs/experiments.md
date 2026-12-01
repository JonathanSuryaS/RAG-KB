# Experiment log

Rule: each experiment changes **one** thing relative to the previous config.
Record the hypothesis before running and the outcome after.

---

## exp0 — Baseline
- **Config:** `configs/exp0_baseline.yaml`
- **Setup:** PyMuPDF text, fixed 512-token chunks (overlap 64), bge-small, dense top-5 to the LLM
- **Result:** _pending_
- **Notes:**

## exp1 — Metadata filter (company/year)
- **Hypothesis:** Most misses retrieve the wrong company's filing. Filtering by the company/year named in the question should give the largest gain.
- **Change:** `retrieve.metadata_filter: company_year`
- **Result:** _pending_

## exp2 — Table-aware parsing/chunking
- **Hypothesis:** Fixed chunks split financial tables, which separates row labels from their values.
- **Change:** `ingest.parser: pdfplumber_tables`, `ingest.chunker: table_aware`
- **Result:** _pending_

## exp3 — Hybrid retrieval
- **Hypothesis:** Exact terms like "Adjusted EBITDA" or "FY2022" are matched better by BM25 than by embeddings.
- **Change:** `retrieve.mode: hybrid`
- **Result:** _pending_

## exp4 — Reranker
- **Hypothesis:** A cross-encoder will reorder the hybrid candidates so that the gold page moves into the top 5.
- **Change:** `retrieve.reranker: <model>`
- **Result:** _pending_
