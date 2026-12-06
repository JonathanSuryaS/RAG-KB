"""Experiment 1: read the company and year from the question text, then build a Pinecone filter.

Only the question text is used, never the answer key.

    find_companies("Roughly how many times has JnJ sold its inventory in FY2022?")
        -> ["JOHNSON_JOHNSON"]
    find_years("... FY2017 - FY2019 3 year average ...")  -> [2017, 2019]
    year_range([2017, 2019])                              -> (2016, 2021)

Year rule: a question about year Y may be answered by reports from Y-1 to Y+2.
  - Y+1, Y+2: an annual report also shows the two years before it (Pfizer's 2019 question is
    answered by its 2021 10-K).
  - Y-1: questions about the outlook for year Y are answered by reports written before it
    (J&J's "expected to accelerate in FY2023?" is answered by its Q4 2022 earnings release).
The `year` label in Pinecone is the report's year, taken from its file name.
"""

import re
from functools import cache

import yaml

from .config import ROOT

COMPANIES_FILE = ROOT / "configs/companies.yaml"
YEARS_BEFORE = 1  # allow reports from Y-1 (outlook questions)
YEARS_AFTER = 2   # allow reports up to Y+2 (comparison columns in later reports)

# "FY2022", "FY 2022", "FY22", "fiscal 2022", "fiscal year 2022", "2022", "Q2 of FY2023"
_FY_SHORT = re.compile(r"\bFY\s?'?(\d{2})\b", re.I)
# A 4-digit number from 1980-2049 counts as a year, UNLESS it looks like an amount:
#   - money or part of a bigger number: "$2010", "1,995", "2,045.5"
#   - a percentage or a quantity: "2000%", "2000 stores", "2045 million"
_UNITS = (r"%|\s*(?:percent|million|billion|thousand|shares|stores|employees|units|"
          r"people|locations|customers|dollars|usd)\b")
_YEAR = re.compile(r"(?<![\d$,.])(19[89]\d|20[0-4]\d)(?![\d,.]\d)(?!" + _UNITS + ")", re.I)


def _word(name: str, ignore_case: bool) -> re.Pattern:
    """Whole-word match: 'AMD' must not match inside 'AMDOCS', and a name is not matched
    right after '$' (so '$3m' is an amount, not the company 3M)."""
    return re.compile(r"(?<![A-Za-z0-9$])" + re.escape(name) + r"(?![A-Za-z0-9])",
                      re.I if ignore_case else 0)


@cache
def companies() -> dict[str, dict]:
    with open(COMPANIES_FILE) as f:
        cos = yaml.safe_load(f)
    for c in cos.values():
        c["_patterns"] = ([_word(n, True) for n in c["names"]]
                          + [_word(n, False) for n in c["exact_case"]])
    return cos


def find_companies(question: str) -> list[str]:
    """Every company named in the question (usually one; empty if none)."""
    return sorted(key for key, c in companies().items()
                  if any(p.search(question) for p in c["_patterns"]))


def find_years(question: str) -> list[int]:
    """Every year mentioned in the question, sorted."""
    years = {int(y) for y in _YEAR.findall(question)}
    years |= {2000 + int(y) for y in _FY_SHORT.findall(question)}
    return sorted(years)


def year_range(years: list[int]) -> tuple[int, int] | None:
    """Report years allowed: earliest year mentioned - YEARS_BEFORE to latest + YEARS_AFTER."""
    return (min(years) - YEARS_BEFORE, max(years) + YEARS_AFTER) if years else None


def company_year_filter(question: str, use_year: bool = True) -> list[dict]:
    """Pinecone filter clauses for the companies (and years) named in the question.

    Returns [] when no company is named: the search then runs unfiltered, like the baseline.
    """
    found = find_companies(question)
    if not found:
        return []
    spellings = sorted({s for key in found for s in companies()[key]["stored_as"]})
    clauses = [{"company": {"$in": spellings}}]
    rng = year_range(find_years(question)) if use_year else None
    if rng:
        clauses.append({"year": {"$gte": rng[0], "$lte": rng[1]}})
    return clauses
