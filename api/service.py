"""The bridge between the API and the RAG pipeline in src/.

Loads each pipeline setup (config, embedding model, reranker, Pinecone connection) once, then answers
questions with the same code the scoring runs use (src.retrieve, src.generate, src.grade), so API
answers match the reported results. One question is answered at a time (a lock): fine for a demo, and it
keeps the local models and the LLM gateway's 20-requests-per-minute limit safe.
"""

import json
import math
import threading
import time
from urllib.parse import quote

from src.config import DATA, ROOT, load_config
from src.evaluate import load_questions
from src.generate import generate
from src.grade import grade
from src.index import vector_store
from src.llm import USAGE
from src.query_filter import find_companies, find_years, year_range
from src.retrieve import retrieve, search_texts
from src.schema import Question

from .pages import contains_value, page_with_value, value_variants
from .schemas import AskResponse, BenchmarkQuestion, Grade, Page, Trace

SETUPS = {
    "final": "configs/rewrite_a.yaml",              # hit@5 0.687, answers 0.640
    "before_rewrite": "configs/answers_best.yaml",  # hit@5 0.540, answers 0.520
    "baseline": "configs/answers_baseline.yaml",    # hit@5 0.353, answers 0.393
}
class UnknownQuestion(Exception):
    """A FinanceBench question id that doesn't exist (the API turns it into HTTP 404)."""


TYPES = {"metrics-generated": "single-figure", "domain-relevant": "analyst-style",
         "novel-generated": "expert-written"}


class RagService:
    def __init__(self) -> None:
        self._setups: dict[str, tuple[dict, object]] = {}
        self._lock = threading.Lock()
        self.questions = {q.qid: q for q in load_questions()}
        with open(DATA / "financebench.jsonl") as f:
            rows = [json.loads(line) for line in f]
        self.references = {r["financebench_id"]: r["answer"] for r in rows}

    def load(self, setup: str) -> tuple[dict, object]:
        """Config + Pinecone store for a setup, loaded once (models load on first use)."""
        if setup not in self._setups:
            cfg = load_config(ROOT / SETUPS[setup])
            self._setups[setup] = (cfg, vector_store(cfg))
        return self._setups[setup]

    def benchmark(self) -> list[BenchmarkQuestion]:
        return [BenchmarkQuestion(qid=q.qid, question=" ".join(q.question.split()), company=q.company,
                                  type=TYPES[q.question_type], doc_name=q.doc_name)
                for q in sorted(self.questions.values(), key=lambda q: (q.company, q.qid))]

    def ask(self, question: str, setup: str = "final", qid: str | None = None) -> AskResponse:
        if qid is not None and qid not in self.questions:
            raise UnknownQuestion(qid)
        q = self.questions[qid] if qid else Question(
            qid="your-question", question=question, reference_answer="", doc_name="", company="",
            gold_pages=[])
        reference = self.references.get(qid) if qid else None
        with self._lock:
            calls0, cost0 = USAGE["calls"], USAGE["cost_idr"]
            cfg, store = self.load(setup)
            t = time.time()  # includes the LLM rewrite (search_texts) when the question is new
            texts = search_texts(q.question, cfg)
            retrieved = retrieve(q, store, cfg)
            t_search = time.time() - t
            t = time.time()
            ans = generate(q, retrieved, cfg)
            t_answer = time.time() - t
            g = grade(q.question, reference, ans, cfg["evaluate"]["judge_model"]) if reference else None
            cost = {"llm_calls": USAGE["calls"] - calls0, "idr": round(USAGE["cost_idr"] - cost0, 1)}

        final_value = ans.final_value if ans.final_value is not None and math.isfinite(ans.final_value) else None
        cited = set(ans.cited_chunks)
        variants = value_variants(final_value) if final_value is not None else []

        def page(r) -> Page:
            c, d = r.chunk, r.detail or {}
            # highlight the answer's number on cited pages, as a whole number only (see pages.py)
            hl = (next((v for v in variants if contains_value(c.text, v)), None)
                  if c.chunk_id in cited else None)
            shown = c.pages[0] + 1
            if hl and len(c.pages) > 1:  # a chunk spanning pages: show the page holding the value
                shown = page_with_value(c.doc_name, [p + 1 for p in c.pages], hl) or shown
            url = f"/pages/{c.doc_name}/{shown}.png" + (f"?highlight={quote(hl)}" if hl else "")
            return Page(doc_name=c.doc_name, page=shown, image_url=url,
                        text=" ".join(c.text.split()), rank=r.rank,
                        search_rank=d.get("before_rerank"), reranker_rank=d.get("reranker_rank"),
                        cited=c.chunk_id in cited,
                        is_gold=(c.doc_name == q.doc_name and bool(set(c.pages) & set(q.gold_pages)))
                        if qid else None)

        top = [page(r) for r in retrieved[: cfg["retrieve"]["context_k"]]]
        years = find_years(q.question)
        return AskResponse(
            question=" ".join(q.question.split()), setup=setup, answer=ans.answer,
            final_value=final_value, found=ans.found,
            cited_pages=[p for p in top if p.cited],
            trace=Trace(companies=find_companies(q.question), years=years,
                        report_years_allowed=year_range(years), search_text=texts["search"],
                        rewrite=texts["rewrite"], top_pages=top,
                        seconds_search=round(t_search, 2), seconds_answer=round(t_answer, 2)),
            grade=Grade(reference=" ".join(str(reference).split()), correct=g["correct"],
                        verdict=g["verdict"], method=g["method"], reason=str(g["reason"]),
                        gold_pages=[p + 1 for p in q.gold_pages], gold_doc=q.doc_name) if g else None,
            cost=cost,
        )
