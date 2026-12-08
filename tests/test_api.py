"""API tests that need no API keys and no network (no /ask: it calls Pinecone and the LLM).

Run:  .venv/bin/python -m pytest tests/
"""

import pytest

from api import pages
from api.pages import value_variants

PDFS = pages.PDF_DIR.exists() and any(pages.PDF_DIR.glob("*.pdf"))


def test_value_variants():
    assert value_variants(1577.0)[:2] == ["1,577", "1577"]
    assert "0.66" in value_variants(0.66)


@pytest.mark.skipif(not PDFS, reason="needs the downloaded PDFs (data/pdfs)")
def test_render_page_and_reject_unknown_reports(tmp_path, monkeypatch):
    monkeypatch.setattr(pages, "CACHE", tmp_path)
    png = pages.render_page("3M_2018_10K", 60, highlight="1,577")
    assert png[:8] == b"\x89PNG\r\n\x1a\n"
    with pytest.raises(FileNotFoundError):
        pages.render_page("../../.env", 1)
    with pytest.raises(IndexError):
        pages.render_page("3M_2018_10K", 9999)
