"""Answer generation with cited pages (`ChatAnthropic` + structured output).

The LLM sees the top `retrieve.context_k` chunks, each labelled with doc + page, and must return
JSON: {"answer": str, "doc_name": str, "cited_pages": [int]}.
"""

from .schema import Answer, Question, Retrieved


def generate(question: Question, retrieved: list[Retrieved], cfg: dict) -> Answer:
    raise NotImplementedError
