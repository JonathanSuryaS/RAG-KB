"""Tests for reading the company and year from a question (experiment 1 filter).

Run:  .venv/bin/python -m pytest tests/
"""

import pytest

from src.query_filter import find_companies, find_years, year_range

CASES = [
    # question, companies expected, years expected
    ("What is 3M's FY2018 capital expenditure?", ["3M"], [2018]),
    ("Q2 of FY2023 quick ratio for 3M", ["3M"], [2023]),
    ("Roughly how many times has JnJ sold its inventory in FY2022?", ["JOHNSON_JOHNSON"], [2022]),
    ("What is the FY2017 - FY2019 3 year average for Amcor?", ["AMCOR"], [2017, 2019]),
    ("From FY21 to FY22, in which AMD segment...", ["AMD"], [2021, 2022]),
    ("On May 26, 2023, by how much did PepsiCo increase...", ["PEPSICO"], [2023]),
    ("Were there any board member nominees with more votes against?", [], []),
    # amounts must not be read as the company 3M (code review finding 2)
    ("Which segment grew by $3M in FY2022?", [], [2022]),
    ("Did Ulta's revenue exceed $3m in FY2022?", ["ULTABEAUTY"], [2022]),
    # amounts must not be read as years (code review finding 4)
    ("In FY2022, did the company have more than 2000 stores?", [], [2022]),
    ("Was capex above 1995 million in FY2015?", [], [2015]),
    ("Is the dividend above $2010 per share in 2022?", [], [2022]),
    ("Headcount of 2,045 people in fiscal 2021", [], [2021]),
]


@pytest.mark.parametrize("question,companies,years", CASES)
def test_company_and_year(question, companies, years):
    assert find_companies(question) == companies
    assert find_years(question) == years


def test_year_range_allows_one_year_before_and_two_after():
    assert year_range([2019]) == (2018, 2021)
    assert year_range([2017, 2019]) == (2016, 2021)
    assert year_range([]) is None


# ---- question cleaning (src/query_clean.py) ----
from src.query_clean import clean_query  # noqa: E402

CLEAN_CASES = [
    ("What is the FY2018 capital expenditure amount (in USD millions) for 3M? Give a response to "
     "the question by relying on the details shown in the cash flow statement.",
     "What is the FY2018 capital expenditure amount for 3M? cash flow statement"),
    ("Using only the information within the balance sheet, how much total assets did Costco have "
     "at the end of FY2021? Answer in USD millions.",
     "how much total assets did Costco have at the end of FY2021? balance sheet"),
    ("Who are the primary customers of Boeing as of FY2022?",
     "Who are the primary customers of Boeing as of FY2022?"),
]


@pytest.mark.parametrize("question,expected", CLEAN_CASES)
def test_clean_query_removes_instructions_keeps_statement(question, expected):
    assert clean_query(question, "instructions") == expected


def test_clean_query_none_and_company():
    q = "Who are the primary customers of Boeing as of FY2022?"
    assert clean_query(q, "none") == q
    assert "Boeing" not in clean_query(q, "instructions_company")


# ---- numeric grading (src/grade.py) ----
from src.grade import _numeric_close, reference_number  # noqa: E402


@pytest.mark.parametrize("pred,reference,ok", [
    (1577.0, "$1577.00", True),
    (1580.0, "$1577.00", True),     # within 1%
    (1650.0, "$1577.00", False),
    (0.67, "0.66", True),           # rounding of a 2-decimal ratio
    (0.70, "0.66", False),
    (10.3, "10.3%", True),
    (0.103, "10.3%", True),         # percentage given as a fraction
    (11.0, "10.3%", False),
    (-0.02, "-0.02", True),
])
def test_numeric_grading(pred, reference, ok):
    assert _numeric_close(pred, reference_number(reference), reference) is ok


def test_reference_number_only_for_plain_numbers():
    assert reference_number("$1577.00") == 1577.0
    assert reference_number("The quick ratio was 0.96") is None


# ---- query rewriting (src/query_rewrite.py), with a fake LLM ----
import src.query_rewrite as qr  # noqa: E402


def test_rewrite_parse_and_fallback():
    good = '```json\n{"statements": ["balance sheet"], "line_items": ["Total current assets"], ' \
           '"search_query": "Costco FY2021 balance sheet: total assets"}\n```'
    assert qr._parse(good)["search_query"] == "Costco FY2021 balance sheet: total assets"
    assert qr._parse("not json at all") is None
    assert qr._parse('{"search_query": "too short"}') is None


def test_rewrite_is_cached(tmp_path, monkeypatch):
    calls = []
    monkeypatch.setattr(qr, "CACHE", tmp_path)
    monkeypatch.setattr(qr, "_CACHE", {})
    monkeypatch.setattr(qr, "chat", lambda *a, **k: calls.append(1) or
                        '{"statements": [], "line_items": [], "search_query": "Nike FY2019 balance sheet total current assets"}')
    first = qr.rewrite("How much total current assets did Nike have in FY2019?", "fake-model")
    monkeypatch.setattr(qr, "_CACHE", {})  # fresh process: must read the saved file, not call the LLM
    second = qr.rewrite("How much total current assets did Nike have in FY2019?", "fake-model")
    assert first == second and len(calls) == 1
