# FinanceBench RAG

> Given long financial filings, can my system find the right page and give the right answer,
> and which design choices measurably improve that?

An **evaluation-driven** RAG system over 10-K/10-Q filings, built with **LangChain** and a
**Pinecone** vector store. Each component is chosen by config, so it can be swapped and measured on
its own. The scoring code is custom.
Every answer returns **answer text + source document + cited page(s)**, which lets retrieval
be scored separately from generation.

## Results

Reported on **all 150** questions, of which 21 are practice ("debug") questions inspected while building (see [Evaluation protocol](#evaluation-protocol)).

| Run | Change vs. previous | hit@1 | hit@3 | hit@5 | hit@10 | Answer acc. | Faithfulness |
|---|---|---|---|---|---|---|---|
| exp0 | Baseline: fixed chunks, dense top-5 | 0.173 | 0.280 | 0.353 | 0.467 | 0.393 | – |
| exp1 | + company/year filter | 0.213 | 0.367 | 0.433 | 0.553 | – | – |
| exp2 | + table-aware chunking | 0.247 | 0.353 | 0.440 | 0.567 | – | – |
| fix A | + one chunk per page (on exp1 chunks) | 0.213 | 0.367 | 0.460 | 0.553 | – | – |
| exp2b | table chunks only (vs fix A row) | 0.227 | 0.367 | 0.447 | 0.547 | – | – |
| exp3 | hybrid BM25 + dense (vs fix A row) | 0.127 | 0.213 | 0.287 | 0.507 | – | – |
| clean | + question cleaning, instructions removed (vs fix A row) | 0.213 | 0.387 | 0.500 | 0.593 | – | – |
| A3 | tables and text searched separately (vs clean row) | 0.247 | 0.393 | 0.467 | 0.587 | – | – |
| exp4 | + reranker bge-reranker-base (vs clean row) | 0.160 | 0.340 | 0.413 | 0.573 | – | – |
| exp4 merged | reranker merged with meaning search (vs clean row) | 0.240 | 0.453 | 0.540 | 0.627 | 0.520 | – |
| 3a-A | + LLM question rewrite, for search and reranker (vs exp4 merged) | 0.440 | 0.633 | **0.687** | 0.773 | **0.640** | – |
| 3a-B | rewrite + original merged, reranker judges original (vs exp4 merged) | 0.253 | 0.500 | 0.567 | 0.693 | – | – |

The full log of runs is in [results/results.csv](results/results.csv) and the notes for each experiment are in [docs/experiments.md](docs/experiments.md).

## Error analysis

See [docs/error_analysis.md](docs/error_analysis.md).

## Dataset

[FinanceBench](https://huggingface.co/datasets/PatronusAI/financebench) open sample: 150 questions
with reference answers, evidence text, and the gold document and page (CC-BY-NC-4.0). Only the
PDFs referenced by these questions are downloaded. Neither the dataset nor the PDFs are committed.

## Pipeline

```
PDF ──ingest──> chunks ──index──> dense (Pinecone) / BM25 ──retrieve──> top-k ──generate──> answer + doc + pages
                                                                          └──evaluate──> hit@k, accuracy, faithfulness
```

| Stage | File | Options to swap |
|---|---|---|
| Parse + chunk | [src/ingest.py](src/ingest.py) | `pymupdf` / `pymupdf_tables`; `fixed` / `table_aware` |
| Index | [src/index.py](src/index.py) | embedding model; BM25 on/off |
| Retrieve | [src/retrieve.py](src/retrieve.py) | dense / hybrid; metadata filter; reranker |
| Generate | [src/generate.py](src/generate.py) | LLM, prompt |
| Evaluate | [src/evaluate.py](src/evaluate.py) | metrics, judge |

## Evaluation protocol

- **hit@k**: the gold document and a gold page are among the top-k retrieved chunks.
- **Answer accuracy**: numeric answers are normalized and compared within a relative tolerance; text answers are scored by an LLM judge against the reference answer.
- **Faithfulness**: an LLM judge checks whether the answer is supported by the retrieved context.
- **Question sets**: all 150 questions are reported. 21 are practice ("debug") questions that may be inspected while building: 20 drawn once with a fixed seed, plus one (3M FY2018 capex) moved over because it was inspected during the baseline. The other 129 ("heldout") are scored separately and not inspected individually before the final error analysis. **Note:** on 2026-12-07 all failures of the best setup were inspected, including held-out questions; experiments after that date were designed with that knowledge.
- **Reproducibility**: each run stores its resolved config and git commit, and the same config with the same seed gives the same metrics.

## Quickstart

```bash
uv venv && source .venv/bin/activate
uv pip install -e ".[dev]"
cp .env.example .env              # add API key

python scripts/download_data.py    # dataset + referenced PDFs -> data/
python -m src.evaluate --config configs/exp0_baseline.yaml
```

## Repository layout

```
configs/     one YAML per experiment (each changes one thing from the previous)
data/        dataset + PDFs (gitignored)
docs/        brief, experiment log, error analysis
src/         pipeline: ingest, index, retrieve, generate, evaluate
scripts/     data download, split creation
results/     results.csv (committed) + per-run artifacts (gitignored)
notebooks/   error analysis
app/         minimal Streamlit demo (built last)
tests/       unit tests for metrics and chunking
```
