"""Request and response formats for the API (pydantic models)."""

from typing import Literal

from pydantic import BaseModel, Field, model_validator

Setup = Literal["final", "before_rewrite", "baseline"]


class AskRequest(BaseModel):
    question: str | None = Field(None, max_length=2000,
                                 description="A question about a company filing; name the company "
                                             "and year. Required unless `qid` is given.")
    setup: Setup = Field("final", description="Which pipeline version to use.")
    qid: str | None = Field(None, description="A FinanceBench question id: adds the reference answer, "
                                              "gold page and grade. `question` is then ignored.")

    @model_validator(mode="after")
    def question_or_qid(self) -> "AskRequest":
        if self.qid is None and len((self.question or "").strip()) < 3:
            raise ValueError("give a question (at least 3 characters) or a FinanceBench qid")
        return self


class Page(BaseModel):
    doc_name: str
    page: int = Field(description="1-indexed, as in a PDF viewer")
    image_url: str
    text: str
    rank: int | None = None              # position in the top pages
    search_rank: int | None = None       # rank from meaning search, before the reranker
    reranker_rank: int | None = None
    cited: bool = False                  # the model cited this page in its answer
    is_gold: bool | None = None          # benchmark questions only


class Trace(BaseModel):
    companies: list[str]
    years: list[int]
    report_years_allowed: tuple[int, int] | None
    search_text: list[str]
    rewrite: dict | None
    top_pages: list[Page]
    seconds_search: float
    seconds_answer: float


class Grade(BaseModel):
    reference: str
    correct: bool
    verdict: str
    method: str
    reason: str
    gold_pages: list[int]                # 1-indexed
    gold_doc: str


class AskResponse(BaseModel):
    question: str
    setup: Setup
    answer: str
    final_value: float | None
    found: bool
    cited_pages: list[Page]
    trace: Trace
    grade: Grade | None = None
    cost: dict


class BenchmarkQuestion(BaseModel):
    qid: str
    question: str
    company: str
    type: str
    doc_name: str
