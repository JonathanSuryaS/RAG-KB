"""Render a PDF page as a PNG image, optionally highlighting a value.

Lets the UI show the actual page an answer came from (e.g. 3M's 2018 cash flow statement with "1,577"
highlighted) instead of flattened chunk text. Only real report names are accepted, so a request can't
read arbitrary files. Rendered images are cached in indexes/page_images/.
"""

import hashlib
import re
from functools import cache

import pymupdf

from src.config import CACHE, PDF_DIR

ZOOM = 2.0  # 2x resolution: sharp enough to read tables
_SAFE_NAME = re.compile(r"^[A-Za-z0-9_\-]+$")


@cache
def known_reports() -> frozenset[str]:
    return frozenset(p.stem for p in PDF_DIR.glob("*.pdf"))


def page_count(doc_name: str) -> int:
    with pymupdf.open(PDF_DIR / f"{doc_name}.pdf") as pdf:
        return pdf.page_count


def value_variants(value: float) -> list[str]:
    """How a number may be written on a page: 1577.0 -> ["1,577", "1577", "1,577.0"]."""
    out = []
    if value == int(value):
        n = int(value)
        out += [f"{n:,}", str(n)]
    out += [f"{value:,.1f}", f"{value:,.2f}", f"{value:.2f}"]
    return list(dict.fromkeys(v.lstrip("-") for v in out))


def render_page(doc_name: str, page: int, highlight: str | None = None) -> bytes:
    """PNG bytes of `page` (1-indexed) of a report, with every occurrence of `highlight` marked."""
    if not _SAFE_NAME.match(doc_name) or doc_name not in known_reports():
        raise FileNotFoundError(doc_name)
    key = hashlib.sha1(f"{doc_name}|{page}|{highlight or ''}|{ZOOM}".encode()).hexdigest()[:16]
    path = CACHE / "page_images" / f"{doc_name}_{page}_{key}.png"
    if path.exists():
        return path.read_bytes()
    with pymupdf.open(PDF_DIR / f"{doc_name}.pdf") as pdf:
        if not 1 <= page <= pdf.page_count:
            raise IndexError(page)
        p = pdf[page - 1]
        if highlight:
            for rect in p.search_for(highlight):
                annot = p.add_highlight_annot(rect)  # in memory only: the PDF file is not changed
                annot.set_colors(stroke=(1, 0.85, 0.1))
                annot.update()
        png = p.get_pixmap(matrix=pymupdf.Matrix(ZOOM, ZOOM)).tobytes("png")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(png)
    return png
