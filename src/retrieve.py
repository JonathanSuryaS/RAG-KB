"""Retrieval strategies (config `retrieve.*`), built from LangChain retrievers.

- mode: dense | hybrid (BM25 + dense via `EnsembleRetriever`, or Pinecone sparse-dense; decided in exp3)
- metadata_filter: none | company | company_year (experiment 1, see query_filter.py)
    The company/year comes from the question text, not from the gold label;
    using the gold doc_name would leak the answer.
- reranker: none | cross-encoder model via `ContextualCompressionRetriever` + `CrossEncoderReranker`
- metadata filters are passed to Pinecone as a query filter

The corpus (`ingest.corpus`) is also applied as a filter: `referenced` restricts search to the
84 docs that FinanceBench questions use; `all` searches all 368 (incl. distractors).
"""

from langchain_pinecone import PineconeVectorStore

from .index import chunk_from_metadata
from .query_filter import company_year_filter
from .schema import Question, Retrieved


def build_filter(question: Question, cfg: dict) -> dict | None:
    clauses = []
    if cfg["ingest"]["corpus"] == "referenced":
        clauses.append({"in_benchmark": {"$eq": True}})
    mode = cfg["retrieve"]["metadata_filter"]
    if mode in ("company", "company_year"):
        # Uses the question text only (company and year named in it), never the answer key.
        clauses += company_year_filter(question.question, use_year=(mode == "company_year"))
    elif mode != "none":
        raise NotImplementedError(mode)
    if not clauses:
        return None
    return clauses[0] if len(clauses) == 1 else {"$and": clauses}


def retrieve(question: Question, store: PineconeVectorStore, cfg: dict) -> list[Retrieved]:
    r = cfg["retrieve"]
    if r["mode"] != "dense" or r["reranker"] != "none":
        raise NotImplementedError(f"mode={r['mode']} reranker={r['reranker']}")
    hits = store.similarity_search_with_score(
        question.question, k=r["top_k"], filter=build_filter(question, cfg)
    )
    return [
        Retrieved(chunk=chunk_from_metadata(doc.id, doc.page_content, doc.metadata),
                  score=float(score), rank=i + 1)
        for i, (doc, score) in enumerate(hits)
    ]
