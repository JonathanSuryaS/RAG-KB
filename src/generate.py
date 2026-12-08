"""Answer generation (step 2): the LLM answers from the retrieved pages only, and says which ones it used.

Input to the LLM:
  - the ORIGINAL question (including its answer-format instructions, e.g. "Answer in USD millions":
    only the search used the cleaned question)
  - the top `retrieve.context_k` chunks (5), numbered [1]..[5] and labelled with report and page

The LLM must reply with one JSON object:
  {"answer": "...",            the answer as a sentence, following the question's format
   "final_value": 1577.0,      the main number in the requested unit, or null for text answers
   "used_excerpts": [1, 3],    which excerpts it relied on
   "found": true}              false if the excerpts do not contain what is needed

The cited excerpt numbers are turned into report + page, so every answer can be traced back to the
pages it came from (the brief's output contract: answer text + source document + page numbers).
"""

import json
import math
import re

from .llm import chat
from .schema import Answer, Question, Retrieved

SYSTEM = """You are a careful financial analyst answering questions about company filings \
(10-K, 10-Q, 8-K, earnings releases).

Rules:
- Use ONLY the numbered excerpts provided. Do not use outside knowledge of the company.
- Excerpts are labelled with the report and the page they come from. Tables may appear as plain \
text, with labels followed by numbers for several years; read column order carefully.
- If a calculation is needed, do it from numbers in the excerpts and keep the requested unit and \
rounding.
- If the excerpts do not contain enough information, say so: set "found" to false and explain \
briefly in "answer". Never guess a number.

Reply with ONE JSON object and nothing else:
{"answer": "<the answer as one or two sentences, following the question's format instructions>",
 "final_value": <the main numeric result as a plain number in the unit the question asks for, \
e.g. 1577.0 or 10.3 or 0.66; null if the answer is not a number>,
 "used_excerpts": [<numbers of the excerpts you relied on>],
 "found": <true or false>}"""


def format_excerpts(retrieved: list[Retrieved]) -> str:
    parts = []
    for i, r in enumerate(retrieved, 1):
        c = r.chunk
        pages = ", ".join(str(p + 1) for p in c.pages)  # shown 1-indexed, like a PDF viewer
        parts.append(f"[{i}] {c.doc_name}, page {pages}\n{c.text.strip()}")
    return "\n\n---\n\n".join(parts)


def _parse(reply: str) -> dict:
    """The JSON object in the reply (models sometimes wrap it in ```json fences or add text)."""
    match = re.search(r"\{.*\}", reply, re.S)
    if match:
        try:
            return json.loads(match.group(0))
        except json.JSONDecodeError:
            pass
    return {"answer": reply.strip(), "final_value": None, "used_excerpts": [], "found": True,
            "parse_error": True}


def generate(question: Question, retrieved: list[Retrieved], cfg: dict) -> Answer:
    g = cfg["generate"]
    context = retrieved[: cfg["retrieve"]["context_k"]]
    user = f"Question: {question.question}\n\nExcerpts:\n\n{format_excerpts(context)}"
    try:
        reply = chat([("system", SYSTEM), ("user", user)], model=g["model"],
                     temperature=g["temperature"], max_tokens=g["max_tokens"])
    except RuntimeError as e:
        if "Empty answer" not in str(e):
            raise
        # the model's thinking used up the whole token limit: record it, don't stop the run
        return Answer(answer="(no answer: the model's thinking exceeded the token limit)",
                      doc_name=None, cited_pages=[], retrieved=context, found=False,
                      parse_error=True)
    data = _parse(reply)
    used = [n for n in data.get("used_excerpts") or [] if isinstance(n, int) and 1 <= n <= len(context)]
    cited = [context[n - 1].chunk for n in used]
    value = data.get("final_value")
    try:
        value = float(value) if value is not None else None
    except (TypeError, ValueError):
        value = None
    if value is not None and not math.isfinite(value):  # "Infinity", 1e400, NaN: treat as no number
        value = None
    return Answer(
        answer=str(data.get("answer", "")).strip(),
        doc_name=cited[0].doc_name if cited else None,
        cited_pages=sorted({p for c in cited for p in c.pages}),
        retrieved=context,
        final_value=value,
        found=bool(data.get("found", True)),
        cited_chunks=[c.chunk_id for c in cited],
        parse_error=bool(data.get("parse_error", False)),
    )
