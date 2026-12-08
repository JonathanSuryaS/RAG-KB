"""FastAPI app: the web service the UI (and anyone else) calls.

Endpoints:
    GET  /health                       the service is up and the final setup is loaded
    POST /ask                          question → answer, cited pages, pipeline trace (+ grade)
    GET  /questions                    the 150 FinanceBench questions (for the UI's picker)
    GET  /companies                    companies and reports available to search
    GET  /pages/{doc_name}/{page}.png  a PDF page as an image; ?highlight=1,577 marks a value

Run locally:
    .venv/bin/uvicorn api.main:app --port 8000
Interactive docs (try every endpoint in the browser): http://localhost:8000/docs
"""

import os
from collections import defaultdict
from contextlib import asynccontextmanager

from fastapi import FastAPI, HTTPException, Query, Response
from fastapi.middleware.cors import CORSMiddleware

from src.ingest import benchmark_docs, doc_meta
from src.query_filter import companies

from .pages import known_reports, render_page
from .schemas import AskRequest, AskResponse, BenchmarkQuestion
from .service import RagService, UnknownQuestion

service: RagService | None = None


@asynccontextmanager
async def lifespan(app: FastAPI):
    global service
    service = RagService()
    service.load("final")  # connect to Pinecone and load the embedding model at startup
    yield


app = FastAPI(title="FinanceBench RAG API", version="1.0",
              description="Answers questions about company filings from the pages it retrieves, "
                          "with cited pages. Correct answers on FinanceBench: 0.640.",
              lifespan=lifespan)

# Browsers only let a web UI on another port call this API if its address is allowed here.
origins = [o.strip() for o in os.environ.get(
    "ALLOWED_ORIGINS", "http://localhost:3000,http://localhost:8501").split(",") if o.strip()]
app.add_middleware(CORSMiddleware, allow_origins=origins, allow_methods=["GET", "POST"],
                   allow_headers=["*"])


@app.get("/health")
def health() -> dict:
    return {"status": "ok" if service else "starting"}


@app.post("/ask", response_model=AskResponse)
def ask(req: AskRequest) -> AskResponse:
    try:
        return service.ask(req.question, setup=req.setup, qid=req.qid)
    except UnknownQuestion:  # only this: other errors must surface as 500, not look like a bad qid
        raise HTTPException(404, f"Unknown FinanceBench question id: {req.qid}")


@app.get("/questions", response_model=list[BenchmarkQuestion])
def questions() -> list[BenchmarkQuestion]:
    return service.benchmark()


@app.get("/companies")
def available_companies() -> list[dict]:
    """Companies and reports the search covers (the 84 FinanceBench filings)."""
    names = {s: key for key, c in companies().items() for s in c["stored_as"]}
    reports = defaultdict(list)
    for doc in sorted(benchmark_docs() & known_reports()):
        m = doc_meta(doc)
        reports[names.get(m["company"], m["company"])].append(
            {"doc_name": doc, "year": m["year"], "type": m["doc_type"]})
    return [{"company": k, "reports": v} for k, v in sorted(reports.items())]


@app.get("/pages/{doc_name}/{page}.png", response_class=Response,
         responses={200: {"content": {"image/png": {}}}})
def page_image(doc_name: str, page: int,
               highlight: str | None = Query(None, max_length=40)) -> Response:
    try:
        png = render_page(doc_name, page, highlight)
    except FileNotFoundError:
        raise HTTPException(404, f"Unknown report: {doc_name}")
    except IndexError:
        raise HTTPException(404, f"{doc_name} has no page {page}")
    return Response(png, media_type="image/png", headers={"Cache-Control": "public, max-age=86400"})
