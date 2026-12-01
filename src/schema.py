"""Data types passed between pipeline stages.

Every stage consumes and produces these, so any stage can be swapped without touching the others.
"""

from dataclasses import dataclass, field


@dataclass
class Chunk:
    chunk_id: str
    doc_name: str          # e.g. "3M_2018_10K"; matches FinanceBench doc_name
    company: str
    year: int | None
    pages: list[int]       # pages this chunk spans; used for hit@k against the gold page
    text: str
    kind: str = "text"     # "text" | "table"


@dataclass
class Retrieved:
    chunk: Chunk
    score: float
    rank: int


@dataclass
class Answer:
    answer: str
    doc_name: str | None
    cited_pages: list[int]
    retrieved: list[Retrieved] = field(default_factory=list)


@dataclass
class Question:
    qid: str
    question: str
    reference_answer: str
    doc_name: str
    company: str
    gold_pages: list[int]
    question_type: str | None = None
