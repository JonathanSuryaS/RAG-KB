"""PDF parsing + chunking.

Parsers (config `ingest.parser`):
  - pymupdf            plain page text (baseline)
  - pdfplumber_tables  page text with tables extracted as markdown (experiment 2)

Chunkers (config `ingest.chunker`):
  - fixed        fixed-size token windows with overlap; page numbers are kept per chunk (baseline)
  - table_aware  never splits a table; tables become their own chunks (experiment 2)
"""

from .schema import Chunk


def parse_pdf(path: str, parser: str) -> list[tuple[int, str]]:
    """Return [(page_number, page_text), ...]. Page numbers are 0-indexed to match FinanceBench."""
    raise NotImplementedError


def chunk_document(pages: list[tuple[int, str]], doc_name: str, cfg: dict) -> list[Chunk]:
    raise NotImplementedError
