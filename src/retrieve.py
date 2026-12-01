"""Retrieval strategies (config `retrieve.*`).

- mode: dense | hybrid (BM25 + dense, fused with reciprocal rank fusion)
- metadata_filter: none | company | company_year
    The company/year comes from the question text, not from the gold label;
    using the gold doc_name would leak the answer.
- reranker: none | cross-encoder model, applied to the fused candidates
"""

from .schema import Question, Retrieved


def retrieve(question: Question, indexes, cfg: dict) -> list[Retrieved]:
    raise NotImplementedError
