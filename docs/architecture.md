# Architecture and product roadmap

The research part (pipeline + evaluation) is done: correct answers 0.393 → 0.640. This document is the
map for turning it into a deployed product. Each step is its own branch and PR into `staging`.

## Components

```
                         ┌──────────────────────────────┐
  user ──► UI (ui/) ────►│  API (api/)  FastAPI          │──► Pinecone (vector database, cloud)
                         │   └─ src/ RAG pipeline        │──► LLM gateway (NibieRouter)
                         │      filter → rewrite →       │
                         │      search → rerank → answer │──► Langfuse (tracing, step 6)
                         └──────────────────────────────┘
                              packaged with Docker (docker/), deployed to the cloud (deploy/)
```

| Folder | What | Step | Status |
|---|---|---|---|
| `src/` | The RAG pipeline and evaluation code | – | ✅ done |
| `configs/` | Experiment configs; `rewrite_a.yaml` is the final setup | – | ✅ done |
| `scripts/` | Data setup, `ask.py` (terminal demo), analysis scripts | – | ✅ done |
| `api/` | FastAPI backend: wraps `src/` as a web service; PDF page images with highlights | 1 | ✅ done |
| `ui/` | The user interface: chat, cited PDF pages, pickers | 2 | 🔲 planned |
| `docker/`, `docker-compose.yml`, `.dockerignore` | Containers for API and UI | 3 | 🔲 planned |
| `.github/workflows/` | CI: run the tests on every PR | 4 | 🔲 planned |
| `deploy/` | Cloud deployment + guardrails (rate limit, spend cap) | 5 | 🔲 planned |
| `src/` (tracing) | Langfuse tracing of each request | 6 | 🔲 planned |
| `src/` (faithfulness) | Faithfulness score, the brief's third metric | 7 | 🔲 planned |

## Roadmap

| Step | What | Depends on | Effort |
|---|---|---|---|
| 1 | **FastAPI backend** (`api/`) | – | ~2 h |
| 2 | **New UI** (`ui/`): Streamlit or Next.js, decided at this step | 1 | ~1 day |
| 3 | **Docker** | 1, 2 | ~1–2 h |
| 4 | **GitHub Actions** CI | – | ~30 min |
| 5 | **Cloud deployment** + guardrails | 3 | ~2–3 h |
| 6 | **Langfuse tracing** | 5 | ~1–2 h |
| 7 | **Faithfulness score** + final README with the live link | 5 | ~0.5 day |

## Design rules

- **The API never changes results:** it calls the same `src/` code as the scoring runs, so the answers
  match the reported 0.640.
- **Secrets only from the environment** (`.env` locally, the platform's secret settings in the cloud);
  never in code, images or the repository.
- **Heavy models load once** when the API starts, not per request.
- **Public deployment needs guardrails first:** rate limiting and a daily spending cap on LLM calls.
- **Data licence:** FinanceBench is CC-BY-NC (non-commercial). A public non-commercial demo is fine.

## Known constraints for deployment

- The embedding model + reranker need about 2–4 GB of RAM.
- The reranker on a cloud CPU is slower than on the Mac's GPU (estimated 20–40 s per question vs ~11 s).
  Options: a smaller reranker, a hosted reranker API, or accepting slower demo answers.
- Search uses the 84 filings uploaded to Pinecone; the PDFs are needed in the container (or a bucket) to
  render cited pages as images.
