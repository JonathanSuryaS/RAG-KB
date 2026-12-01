"""Sanity-check the gold labels against the downloaded PDFs.

For every evidence item, compare the dataset's `evidence_text_full_page` with the PDF text at
page offsets -1/0/+1 around `evidence_page_num`. This tells us:
  - whether page numbers are 0- or 1-indexed (which offset matches best)
  - which gold labels don't match their page (bad labels or parsing differences)

Usage:
    python scripts/check_data.py
"""

import json
import re
from collections import Counter
from pathlib import Path

import pymupdf

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
MATCH_THRESHOLD = 0.5


def tokens(text: str) -> set[str]:
    return set(re.findall(r"[a-z0-9]+", text.lower()))


def overlap(evidence: str, page: str) -> float:
    """Fraction of evidence tokens found on the page."""
    ev = tokens(evidence)
    return len(ev & tokens(page)) / len(ev) if ev else 0.0


def main() -> None:
    rows = [json.loads(line) for line in open(DATA / "financebench.jsonl")]
    best_offsets = Counter()
    weak = []
    page_text_cache: dict[str, list[str]] = {}

    for row in rows:
        for ev in row["evidence"]:
            doc = ev["doc_name"]
            if doc not in page_text_cache:
                with pymupdf.open(DATA / "pdfs" / f"{doc}.pdf") as pdf:
                    page_text_cache[doc] = [p.get_text() for p in pdf]
            pages = page_text_cache[doc]
            p = ev["evidence_page_num"]
            scores = {
                off: overlap(ev["evidence_text_full_page"], pages[p + off])
                for off in (-1, 0, 1)
                if 0 <= p + off < len(pages)
            }
            best = max(scores, key=scores.get)
            best_offsets[best] += 1
            if scores.get(0, 0) < MATCH_THRESHOLD:
                weak.append((row["financebench_id"], doc, p, len(pages), scores))

    n = sum(best_offsets.values())
    print(f"{n} evidence items over {len(page_text_cache)} docs")
    print("Best-matching page offset (0 => evidence_page_num is a 0-indexed PDF page):")
    for off, c in sorted(best_offsets.items()):
        print(f"  offset {off:+d}: {c}")
    print(f"\nGold pages with overlap < {MATCH_THRESHOLD} at offset 0: {len(weak)}")
    for qid, doc, p, npages, scores in weak:
        s = ", ".join(f"{o:+d}:{v:.2f}" for o, v in scores.items())
        print(f"  {qid}  {doc}  page {p}/{npages}  [{s}]")


if __name__ == "__main__":
    main()
