"""Render a PDF page as a PNG image, optionally highlighting a value.

Lets the UI show the actual page an answer came from (e.g. 3M's 2018 cash flow statement with "1,577"
highlighted) instead of flattened chunk text.

Safety (from code review of PR #7):
- only real report names are accepted, so a request can't read other files;
- only plain pages (no highlight) are cached on disk, where the number of files is bounded by the number
  of pages; highlighted renders use a small in-memory cache, so random `highlight` values can't fill
  the disk;
- disk writes go to a temporary file first and are then swapped in, so parallel requests never read a
  half-written image;
- highlighting matches whole numbers only ("1,577" highlights "(1,577)" but not "21,577"), and values
  with fewer than 3 digits are not highlighted (a "7" would match everywhere).
"""

import math
import os
import re
from functools import cache, lru_cache

import pymupdf

from src.config import CACHE, PDF_DIR

ZOOM = 2.0           # 2x resolution: sharp enough to read tables
MIN_DIGITS = 3       # don't highlight values with fewer digits than this
_SAFE_NAME = re.compile(r"^[A-Za-z0-9_\-]+$")
_STRIP = "()$%,;:"   # punctuation around numbers in tables: "(1,577)" -> "1,577"


@cache
def known_reports() -> frozenset[str]:
    return frozenset(p.stem for p in PDF_DIR.glob("*.pdf"))


def value_variants(value: float) -> list[str]:
    """How a number may be written on a page: 1577.0 -> ["1,577", "1577", "1,577.0", ...].
    Empty for non-finite values (inf, nan) and for values with fewer than MIN_DIGITS digits."""
    if value is None or not math.isfinite(value):
        return []
    out = []
    if value == int(value):
        n = int(value)
        out += [f"{n:,}", str(n)]
    out += [f"{value:,.1f}", f"{value:,.2f}", f"{value:.2f}"]
    out = [v.lstrip("-") for v in out]
    return [v for v in dict.fromkeys(out) if sum(ch.isdigit() for ch in v) >= MIN_DIGITS]


def _token(word: str) -> str:
    return word.strip(_STRIP)


def contains_value(text: str, value: str) -> bool:
    """Whole-number match: "1,577" is in "Total $ 1,577 $1,373" but not in "21,577" or "1,5770"."""
    return any(_token(w) == value for w in text.split())


def page_with_value(doc_name: str, pages: list[int], value: str) -> int | None:
    """The first of `pages` (1-indexed) whose PDF text contains `value` as a whole number."""
    with pymupdf.open(PDF_DIR / f"{doc_name}.pdf") as pdf:
        for p in pages:
            if 1 <= p <= pdf.page_count and contains_value(pdf[p - 1].get_text(), value):
                return p
    return None


def _render(doc_name: str, page: int, highlight: str | None) -> bytes:
    with pymupdf.open(PDF_DIR / f"{doc_name}.pdf") as pdf:
        if not 1 <= page <= pdf.page_count:
            raise IndexError(page)
        p = pdf[page - 1]
        if highlight:
            for x0, y0, x1, y1, word, *_ in p.get_text("words"):
                if _token(word) == highlight:
                    annot = p.add_highlight_annot(pymupdf.Rect(x0, y0, x1, y1))  # in memory only
                    annot.set_colors(stroke=(1, 0.85, 0.1))
                    annot.update()
        return p.get_pixmap(matrix=pymupdf.Matrix(ZOOM, ZOOM)).tobytes("png")


@lru_cache(maxsize=128)  # ~128 recent highlighted pages in memory (~25 MB), oldest dropped first
def _render_highlighted(doc_name: str, page: int, highlight: str) -> bytes:
    return _render(doc_name, page, highlight)


def render_page(doc_name: str, page: int, highlight: str | None = None) -> bytes:
    """PNG bytes of `page` (1-indexed) of a report, with whole-number matches of `highlight` marked."""
    if not _SAFE_NAME.match(doc_name) or doc_name not in known_reports():
        raise FileNotFoundError(doc_name)
    if highlight:
        return _render_highlighted(doc_name, page, highlight)
    path = CACHE / "page_images" / f"{doc_name}_{page}_z{ZOOM:g}.png"
    if path.exists():
        return path.read_bytes()
    png = _render(doc_name, page, None)
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(f".{os.getpid()}.tmp")
    tmp.write_bytes(png)
    os.replace(tmp, path)  # atomic: readers see the old state or the complete file, never half
    return png
