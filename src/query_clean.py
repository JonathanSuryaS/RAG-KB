"""Clean a question before searching (idea A2 from the "agentic RAG for FinanceBench" article).

Many FinanceBench questions carry instruction text that is about the ANSWER FORMAT, not about
WHAT to find, e.g.
    "Answer in units of percents and round to one decimal place."
    "If the quick ratio is not relevant to measure liquidity, please state that and explain why."
    "You are an investment banker and your only resource(s) to answer the following question
     is (are): the statement of financial position and the cash flow statement."
Words like "round", "units", "response", "details" match the wrong pages (experiment 3 showed
this for keyword search). So for SEARCH we remove that text. Two things are kept:
  - statement names mentioned inside instructions ("cash flow statement", "balance sheet"):
    they say which table holds the answer
  - definitions ("... is defined as: cash from operations / total current liabilities"):
    they name the line items to look for

Modes (config `retrieve.clean_query`):
  none                  search with the original question (default)
  instructions          remove instruction text
  instructions_company  also remove the company's names (the company/year filter has already
                        picked that company's reports, so its name adds nothing to the search)

The rules were written from the 21 practice questions only. The company/year filter always
reads the ORIGINAL question.
"""

import re

from .query_filter import companies, find_companies

_STATEMENTS = re.compile(
    r"balance sheets?|statements? of financial position|income statements?|"
    r"statements? of (?:income|operations|earnings)|cash flow statements?|"
    r"statements? of cash flows?", re.I)

# Whole sentences that are only about how to answer.
_INSTRUCTION_SENTENCE = re.compile(
    r"^(?:answer in|round (?:your|the) answer|give a response|calculate (?:\(or extract\) )?"
    r"(?:the answer|what was asked)|please utili[sz]e|if .*(?:explain why|state that)|"
    r"you are an? [\w\s]+ and your only resource)", re.I)
# Lead-ins such as "Using only the information within the balance sheet, ..."
_LEAD_IN = re.compile(
    r"^(?:using only|according to|taking into account|based on|relying on)[^,]*,\s*", re.I)
# Preambles ending in "Here's the question:"
_PREAMBLE = re.compile(r"^.*?here'?s the question:\s*", re.I | re.S)
# Parentheses that only give answer units: "(in USD millions)", "(in units of percents and round ...)"
_UNITS_PAREN = re.compile(r"\(\s*in (?:units of|usd|millions|thousands|billions)[^)]*\)", re.I)
# Trailing clauses: "; if conventional inventory management is not meaningful ... explain why."
_IF_CLAUSE = re.compile(r";\s*if\b.*?(?:explain why|state that)[^.]*\.?", re.I)
_SENTENCE_END = re.compile(r"(?<=[.?!])\s+")
MIN_WORDS = 3  # if cleaning leaves fewer words than this, search with the original question


def _statements_in(text: str) -> list[str]:
    return [m.group(0).lower() for m in _STATEMENTS.finditer(text)]


def _remove_company(text: str, question: str) -> str:
    for key in find_companies(question):
        c = companies()[key]
        for pattern in c["_patterns"]:
            text = pattern.sub(" ", text)
    text = re.sub(r"\s+'s\b|\s+’s\b", " ", text)  # leftover possessive: "for 's" -> "for"
    return text


def clean_query(question: str, mode: str = "none") -> str:
    """The text to search with. The original question is returned for mode 'none'."""
    if mode == "none":
        return question
    if mode not in ("instructions", "instructions_company"):
        raise NotImplementedError(mode)

    kept_statements: list[str] = []
    text = question
    pre = _PREAMBLE.match(text)
    if pre:
        kept_statements += _statements_in(pre.group(0))
        text = text[pre.end():]
    text = _UNITS_PAREN.sub(" ", text)
    for m in _IF_CLAUSE.finditer(text):
        kept_statements += _statements_in(m.group(0))
    text = _IF_CLAUSE.sub(".", text)

    sentences = []
    for sentence in _SENTENCE_END.split(text.strip()):
        lead = _LEAD_IN.match(sentence)
        if lead:
            kept_statements += _statements_in(lead.group(0))
            sentence = sentence[lead.end():]
        if _INSTRUCTION_SENTENCE.match(sentence):
            kept_statements += _statements_in(sentence)
            continue
        sentences.append(sentence)
    text = " ".join(sentences)

    if mode == "instructions_company":
        text = _remove_company(text, question)

    missing = [s for s in dict.fromkeys(kept_statements) if s not in text.lower()]
    text = " ".join([text] + missing)
    text = " ".join(text.split()).strip()
    return text if len(text.split()) >= MIN_WORDS else question
