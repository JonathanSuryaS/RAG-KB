"""Experiment 2: table-aware chunking.

For each page:
  1. Find the tables with PyMuPDF's `find_tables`.
  2. Each table becomes its own chunk(s), never mixed with other text:
       - its rows are written one per line, cells separated by " | "
         ("Depreciation and amortization | 1,488 | 1,544 | 1,474")
       - it starts with the lines just above the table, which usually hold the table's title and
         column years ("Consolidated Statement of Cash Flows ... (Millions) 2018 2017 2016")
       - a table too long for the embedding model is split by rows, and every part starts with
         that same title, so no part loses its labels
       - if the table comes out garbled (labels and numbers lumped into a few cells), its rows
         are rebuilt from where each word sits on the page
  3. The text outside the tables is split into smaller chunks than the baseline, so each covers
     fewer topics.

Settings (config `ingest`):
  table_max_tokens   max tokens per table chunk (the embedding model reads 512)
  chunk_size         max tokens per text chunk
  chunk_overlap      tokens repeated between consecutive text chunks
"""

import re
from functools import cache

import pymupdf
from transformers import AutoTokenizer

TITLE_POINTS = 90       # how far above a table to look for its title and column years (1 pt = 1/72 inch)
TITLE_MAX_WORDS = 60    # keep at most this many words of that title text (the ones nearest the table)
GARBLED_NEWLINES = 3    # a cell with this many line breaks means the table came out garbled
MIN_TABLE_ROWS = 2      # fewer rows than this is not treated as a table
ROW_TOLERANCE = 3       # words whose vertical centres differ by <= this (pt) are on the same row
CELL_GAP = 12           # a horizontal gap wider than this (pt) between words starts a new cell
_YEAR = re.compile(r"\b(19|20)\d{2}\b")


@cache
def _tokenizer(model: str):
    return AutoTokenizer.from_pretrained(model)


def _tokens(model: str, text: str) -> int:
    return len(_tokenizer(model).encode(text, add_special_tokens=False))


def _one_line(text: str) -> str:
    return " ".join(text.split())


def _rows_from_word_positions(page: pymupdf.Page, box) -> list[str]:
    """Fallback for garbled tables: rebuild rows from where each word sits on the page.
    Words at the same height form one row; a wide horizontal gap starts a new cell."""
    words = page.get_text("words", clip=box)  # (x0, y0, x1, y1, word, ...)
    lines: list[list] = []
    for w in sorted(words, key=lambda w: ((w[1] + w[3]) / 2, w[0])):
        mid = (w[1] + w[3]) / 2
        if lines and abs(lines[-1][0] - mid) <= ROW_TOLERANCE:
            lines[-1][1].append(w)
        else:
            lines.append([mid, [w]])
    rows = []
    for _, ws in lines:
        ws.sort(key=lambda w: w[0])
        cells, cell = [], [ws[0][4]]
        for prev, w in zip(ws, ws[1:]):
            if w[0] - prev[2] > CELL_GAP:
                cells.append(" ".join(cell))
                cell = []
            cell.append(w[4])
        cells.append(" ".join(cell))
        cells = [c for c in cells if c != "$"]
        if cells:
            rows.append(" | ".join(cells))
    return rows


def _table_rows(page: pymupdf.Page, table) -> tuple[list[str], bool]:
    """The table as lines of text, and whether it was garbled (word-position fallback used)."""
    cells = [[(c or "").strip() for c in row] for row in table.extract()]
    if any(c.count("\n") >= GARBLED_NEWLINES for row in cells for c in row):
        return _rows_from_word_positions(page, table.bbox), True
    rows = []
    for row in cells:
        values = [_one_line(c) for c in row if c and c != "$"]  # lone "$" cells carry no meaning
        if values:
            rows.append(" | ".join(values))
    return rows, False


def _title_above(page: pymupdf.Page, table) -> str:
    """Text just above the table: usually its title and column years."""
    top = table.bbox[1]
    clip = pymupdf.Rect(page.rect.x0, max(page.rect.y0, top - TITLE_POINTS), page.rect.x1, top)
    words = _one_line(page.get_text(clip=clip).replace("Table of Contents", "")).split()
    return " ".join(words[-TITLE_MAX_WORDS:])


def _pack(title: str, rows: list[str], max_tokens: int, model: str) -> list[str]:
    """Split a table's rows into parts that fit max_tokens, each part starting with the title."""
    budget = max_tokens - _tokens(model, title) - 2
    parts, current, used = [], [], 0
    for row in rows:
        n = _tokens(model, row) + 1
        if current and used + n > budget:
            parts.append(current)
            current, used = [], 0
        current.append(row)  # a single row longer than the budget is kept whole
        used += n
    if current:
        parts.append(current)
    return [(title + "\n" if title else "") + "\n".join(p) for p in parts]


def _outside_text(page: pymupdf.Page, table_boxes: list[pymupdf.Rect]) -> str:
    """Page text with the table areas left out (a text block counts as inside a table if
    more than half of it lies within the table)."""
    kept = []
    for x0, y0, x1, y1, text, *_ in page.get_text("blocks"):
        block = pymupdf.Rect(x0, y0, x1, y1)
        area = block.get_area() or 1
        if all((block & box).get_area() / area <= 0.5 for box in table_boxes):
            kept.append(text.strip())
    return "\n\n".join(t for t in kept if t)


def chunk_page(page: pymupdf.Page, text_splitter, ing: dict, model: str) -> list[tuple[str, str]]:
    """[(kind, text), ...] for one page; kind is "table" or "text"."""
    out, table_boxes = [], []
    for table in page.find_tables().tables:
        rows, _garbled = _table_rows(page, table)
        if len(rows) < MIN_TABLE_ROWS:
            continue  # not really a table: leave its text to the normal text chunks
        table_boxes.append(pymupdf.Rect(table.bbox))
        title = _title_above(page, table)
        # If one of the first rows holds the column years ("(Millions) | 2018 | 2017 | 2016"),
        # repeat it with the title in every part, so later parts keep their years.
        for i, row in enumerate(rows[:3]):
            if len(_YEAR.findall(row)) >= 2:
                title = f"{title}\n{row}" if title else row
                rows = rows[:i] + rows[i + 1:]
                break
        out += [("table", t) for t in _pack(title, rows, ing["table_max_tokens"], model)]
    text = _outside_text(page, table_boxes)
    if text.strip():
        out += [("text", t) for t in text_splitter.split_text(text)]
    return out
