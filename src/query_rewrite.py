"""Step 3a: rewrite a question into the words a filing actually uses, before searching.

Many questions use analyst words ("quick ratio", "capital intensive", "capex", "EBITDA") that the
page holding the numbers never contains: a balance sheet lists "Total current assets", a cash
flow statement lists "Purchases of property, plant and equipment". Meaning search then finds pages
that TALK about the topic instead of the statement with the numbers (the main remaining failure,
docs/failures_best.md). Here an LLM names the statements and line items (or, for text questions,
the report sections) and writes a search query in filing terms.

    "Does American Water Works have positive working capital based on FY2022 data? ..."
      -> "American Water Works FY2022 balance sheet: total current assets, total current liabilities"

Rewrites are cached in indexes/rewrites/<model>.jsonl (keyed by prompt version + question), so each
question is rewritten once and reruns are free and identical. If the reply can't be used, the
caller falls back to the cleaned question.

Used via retrieve.clean_query (see retrieve.py):
  rewrite       search AND rerank with the rewritten query                       (version A)
  rewrite_plus  candidates from the cleaned question AND the rewritten query,
                merged by rank; the reranker judges against the cleaned question  (version B)
"""

import hashlib
import json
import re

from .config import CACHE
from .llm import chat

PROMPT_VERSION = 2  # raise when SYSTEM changes, so cached rewrites from an older prompt are not reused
# v1 -> v2 (2026-12-07, before any scoring): added the length rule. v1 rewrites of the 21 practice
# questions were often long keyword lists (e.g. ~35 words for Pfizer), which blur the single
# meaning-fingerprint the search uses.
MIN_WORDS = 3

SYSTEM = """You help a search engine find the right pages in company filings (10-K, 10-Q, 8-K, \
earnings releases). Rewrite the user's question into the words those pages actually use.

Rules:
- Keep the company name and the fiscal year(s) or quarter from the question.
- For questions about numbers or ratios: name the financial statement(s) that hold the inputs \
(income statement, balance sheet, cash flow statement) and the line items as filings usually write \
them, e.g. "Purchases of property, plant and equipment" for capex, "Total current assets", \
"Cost of products sold", "Depreciation and amortization".
- For questions about text (risks, customers, legal matters, strategy, drivers of a change, \
guidance): name the report section(s) where it would be discussed (e.g. "Risk Factors", \
"Legal Proceedings", "Business", "Management's Discussion and Analysis", "Outlook") and the key terms.
- Keep search_query short: at most about 20 words, with only the most important statement(s), \
line items or section. Do not list everything that might be relevant, and do not repeat the \
question's own analyst terms (e.g. "quick ratio", "capital intensive") if the filing would not use them.
- Do NOT answer the question and do NOT add numbers.
- Do NOT include instructions about the answer format or perspective (rounding, units, \
"respond as an analyst", "explain why").

Reply with ONE JSON object and nothing else:
{"statements": [<statements or report sections>],
 "line_items": [<line items or key terms>],
 "search_query": "<one line: company, fiscal year, statements/sections and line items/terms>"}"""

_CACHE: dict[str, dict[str, dict]] = {}


def _cache_file(model: str):
    return CACHE / "rewrites" / (model.replace("/", "__") + ".jsonl")


def _cached(model: str) -> dict[str, dict]:
    if model not in _CACHE:
        path, store = _cache_file(model), {}
        if path.exists():
            with open(path) as f:
                for line in f:
                    rec = json.loads(line)
                    store[rec["key"]] = rec
        _CACHE[model] = store
    return _CACHE[model]


def _parse(reply: str) -> dict | None:
    m = re.search(r"\{.*\}", reply, re.S)
    if not m:
        return None
    try:
        data = json.loads(m.group(0))
    except json.JSONDecodeError:
        return None
    query = " ".join(str(data.get("search_query", "")).split())
    if len(query.split()) < MIN_WORDS:
        return None
    return {"statements": data.get("statements") or [], "line_items": data.get("line_items") or [],
            "search_query": query}


def rewrite(question: str, model: str) -> dict | None:
    """{"statements", "line_items", "search_query"} for a question, or None if the LLM's reply
    could not be used (the caller then searches with the cleaned question)."""
    key = hashlib.sha1(f"v{PROMPT_VERSION}\x00{question}".encode()).hexdigest()
    store = _cached(model)
    if key not in store:
        try:
            reply = chat([("system", SYSTEM), ("user", question)], model=model, max_tokens=4096)
            parsed = _parse(reply)
        except RuntimeError:  # e.g. the model's thinking used up the token limit
            parsed = None
        rec = {"key": key, "question": question, "rewrite": parsed}
        path = _cache_file(model)
        path.parent.mkdir(parents=True, exist_ok=True)
        with open(path, "a") as f:
            f.write(json.dumps(rec) + "\n")
        store[key] = rec
    return store[key]["rewrite"]
