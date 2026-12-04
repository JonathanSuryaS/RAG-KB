# Experiment log

Rule: each experiment changes **one** thing relative to the previous config.
Record the hypothesis before running and the outcome after.

---

## exp0 — Baseline
- **Config:** `configs/exp0_baseline.yaml`
- **Setup:** PyMuPDF text, fixed 512-token chunks (overlap 64), bge-small, dense top-5 to the LLM
- **Result (retrieval, 84-filing corpus, all 150):** hit@1 0.173 · hit@3 0.280 · **hit@5 0.353** (95% CI 0.28–0.43) · hit@10 0.467 · doc_hit@5 0.813 · MRR 0.255. Answer accuracy: _pending_.
- **Notes:** the right filing is usually found (81%) but not the right page. Weakest type: domain-relevant (hit@5 0.16). Practice-set misses analysed in [error_analysis.md](error_analysis.md): mostly wording mismatch on calculation questions and wrong-filing chunks; 2 of 11 misses had the answer on a non-gold page.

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
