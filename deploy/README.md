# deploy/

Cloud deployment (roadmap step 5, see docs/architecture.md).

**Platform: to decide at step 5**

| Option | Pros | Cons |
|---|---|---|
| Google Cloud Run | Real cloud for a CV; runs Docker; scales to zero | Account + billing setup; slow first request while models load |
| AWS App Runner / ECS | The most requested cloud | More setup |
| Hugging Face Spaces | Easiest; free CPU tier with enough memory | Less "enterprise" |

**Required before going public**
- Secrets in the platform's secret settings (never in the image): `PINECONE_API_KEY`, `LLM_API_KEY`,
  `LLM_BASE_URL`. Rotate the keys that were shared during development first.
- Guardrails: rate limiting per visitor, a daily cap on LLM spending, optionally a demo password.
- Enough memory for the embedding model + reranker (about 2–4 GB).
- The PDFs for page images: inside the image, or in a cloud bucket.
- FinanceBench is CC-BY-NC: non-commercial demo only.
