# Container for the FastAPI backend. Roadmap step 3 (see docs/architecture.md).
#
# Planned:
#   - base: python:3.11-slim
#   - install the project from pyproject.toml / requirements.lock (CPU-only torch to keep the image small)
#   - pre-download the embedding model and reranker at build time, so the first request is not slow
#   - copy src/, api/, configs/; the PDFs come from a mounted folder or a cloud bucket
#   - secrets (PINECONE_API_KEY, LLM_API_KEY, LLM_BASE_URL) come from the environment, never baked in
#   - run: uvicorn api.main:app --host 0.0.0.0 --port 8000
#
# TODO (step 3)
