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
