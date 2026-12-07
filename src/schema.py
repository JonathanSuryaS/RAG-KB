"""Data types passed between pipeline stages.

Every stage consumes and produces these, so any stage can be swapped without touching the others.
"""

from dataclasses import dataclass, field


@dataclass
class Chunk:
    chunk_id: str          # "<doc_name>:<page>:<n>", stable so re-uploads overwrite, never duplicate
    doc_name: str          # e.g. "3M_2018_10K"; matches FinanceBench doc_name
    company: str           # filename key, e.g. "3M", "JOHNSON_JOHNSON"
    year: int | None
    doc_type: str          # "10K" | "10Q" | "8K" | "EARNINGS" | "annualreport"
    pages: list[int]       # 0-indexed pages this chunk spans; scored against the gold page
    text: str
    in_benchmark: bool     # doc is referenced by a FinanceBench question
    kind: str = "text"     # "text" | "table"


@dataclass
class Retrieved:
    chunk: Chunk
    score: float
    rank: int
    detail: dict | None = None  # hybrid: this chunk's rank in each list, e.g. {"dense": 3, "keyword": 1}


@dataclass
class Answer:
    answer: str
    doc_name: str | None       # report of the first cited excerpt
    cited_pages: list[int]     # 0-indexed pages of the cited excerpts
    retrieved: list[Retrieved] = field(default_factory=list)  # the excerpts the LLM was shown
    final_value: float | None = None   # main number of the answer, in the unit asked (None: text)
    found: bool = True                 # False: the LLM said the excerpts lack the information
    cited_chunks: list[str] = field(default_factory=list)
    parse_error: bool = False          # the reply was not valid JSON (answer = raw reply)


@dataclass
class Question:
    qid: str
    question: str
    reference_answer: str
    doc_name: str
    company: str
    gold_pages: list[int]
    question_type: str | None = None
