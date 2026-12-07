# Project brief

## Goal
Build a RAG system over long financial filings (10-K/10-Q PDFs) and show, with measured
numbers, which design choices improve retrieval and answer accuracy. This is an
**evaluation-driven** project: most of the effort goes into the eval harness, the experiments
and the error analysis. The UI comes last and stays minimal.

## Dataset
- FinanceBench open sample: `PatronusAI/financebench` on Hugging Face (150 questions, CC-BY-NC-4.0).
- Each row has a question, a reference answer, evidence text, and the gold document + page.
- PDFs: https://github.com/patronus-ai/financebench/tree/main/pdfs. Download only the docs referenced by the 150 questions.
- The filings are long (100+ pages) and table-heavy.

## Stack
_Changed 2026-12-01: originally "plain Python, no LangChain, FAISS". Switched to LangChain +
Pinecone to build hands-on skills with a widely used production stack._

- **Pipeline: LangChain.** Loaders, splitters, retrievers and the LLM call use LangChain
  components. Which component is used is still chosen by config, one change per experiment.
- **Vector store: Pinecone** (serverless) via `langchain-pinecone`. One index; one namespace
  per ingest/embedding config so retrieval-only experiments reuse the same vectors.
- **Sparse retrieval:** LangChain `BM25Retriever` (`rank_bm25`).
- **LLM:** _changed 2026-12-07_: `deepseek-v4.1-flash-1017` (a reasoning model) via NibieRouter, an OpenAI-compatible gateway, using `langchain-openai` (`src/llm.py`). Originally planned: Claude via `langchain-anthropic`.
- **Scoring stays custom.** The eval harness (hit@k, correctness, faithfulness) is our own code,
  not a framework. RAGAS may be added later as a comparison.
- Every run (config + metrics) is logged.

## Output contract
Every answer returns the answer text, the source document, and the page number(s) used.

## Metrics
1. Retrieval hit@k (k = 1, 3, 5, 10). This is the most important metric.
2. Answer correctness: numeric answers use normalized match with a tolerance; text answers use an LLM judge.
3. Faithfulness: is the answer supported by the retrieved context?

## Experiments (one change at a time)
0. Baseline: fixed-size chunks, one embedding model, top-5 dense retrieval
1. Metadata filtering by company/year
2. Table-aware parsing/chunking
3. Hybrid retrieval (BM25 + dense)
4. Reranker on top of hybrid

## Deliverables
README results table, an error analysis (the section that matters most), and a minimal Streamlit demo.

## Rules
- The eval harness comes before the UI.
- Never tune on the reported questions without saying so. Use a held-out split.
- Runs are reproducible: the same seed and config give the same metrics.

## Timeline (~2–3 weeks)
- Week 1: ingest + baseline + eval harness
- Week 2: experiments 1–4
- Final days: error analysis, README, demo
