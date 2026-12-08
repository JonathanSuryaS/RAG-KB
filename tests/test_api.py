"""API tests that need no API keys and no network (no /ask: it calls Pinecone and the LLM).

Run:  .venv/bin/python -m pytest tests/
"""

import math

import pytest

from api import pages
from api.pages import contains_value, value_variants

PDFS = pages.PDF_DIR.exists() and any(pages.PDF_DIR.glob("*.pdf"))


def test_value_variants():
    assert value_variants(1577.0)[:2] == ["1,577", "1577"]
    assert "0.66" in value_variants(0.66)


def test_value_variants_skip_unsafe_values():  # code review: inf/nan crashed; short values matched everywhere
    assert value_variants(math.inf) == [] and value_variants(math.nan) == []
    assert "7" not in value_variants(7.0) and "7.0" not in value_variants(7.0)  # too short to highlight


def test_contains_value_matches_whole_numbers_only():
    assert contains_value("Total $ (1,577) $1,373", "1,577")
    assert not contains_value("Total 21,577 and 1,5770", "1,577")


@pytest.mark.skipif(not PDFS, reason="needs the downloaded PDFs (data/pdfs)")
def test_render_page_and_reject_unknown_reports(tmp_path, monkeypatch):
    monkeypatch.setattr(pages, "CACHE", tmp_path)
    png = pages.render_page("3M_2018_10K", 60, highlight="1,577")
    assert png[:8] == b"\x89PNG\r\n\x1a\n"
    assert list(tmp_path.glob("**/*.png")) == []        # highlighted renders are not written to disk
    pages.render_page("3M_2018_10K", 60)
    assert len(list(tmp_path.glob("**/*.png"))) == 1    # plain pages are cached, no temp files left
    assert list(tmp_path.glob("**/*.tmp")) == []
    with pytest.raises(FileNotFoundError):
        pages.render_page("../../.env", 1)
    with pytest.raises(IndexError):
        pages.render_page("3M_2018_10K", 9999)


@pytest.mark.skipif(not PDFS, reason="needs the downloaded PDFs (data/pdfs)")
def test_page_with_value():
    assert pages.page_with_value("3M_2018_10K", [59, 60], "1,577") in (59, 60)
    assert pages.page_with_value("3M_2018_10K", [1], "1,577") is None
