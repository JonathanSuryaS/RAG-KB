"""Download the FinanceBench open sample and only the PDFs it references.

Usage:
    python scripts/download_data.py          # 84 PDFs referenced by the questions
    python scripts/download_data.py --all    # all 368 PDFs in the repo (adds distractors)

Outputs:
    data/financebench.jsonl     one question per line (all original fields)
    data/pdfs/<doc_name>.pdf    the 84 filings referenced by the questions

Re-running is safe: PDFs that already exist and are valid are skipped.
"""

import argparse
import json
import sys
import time
from pathlib import Path

import requests
from datasets import load_dataset
from tqdm import tqdm

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
PDF_DIR = DATA / "pdfs"
DATASET_ID = "PatronusAI/financebench"
PDF_URL = "https://raw.githubusercontent.com/patronus-ai/financebench/main/pdfs/{doc}.pdf"
LIST_URL = "https://api.github.com/repos/patronus-ai/financebench/contents/pdfs"


def list_all_docs() -> list[str]:
    """Every PDF in the FinanceBench repo (368), including ones no question references."""
    r = requests.get(LIST_URL, timeout=60)
    r.raise_for_status()
    return sorted(x["name"][:-4] for x in r.json() if x["name"].endswith(".pdf"))


def is_pdf(path: Path) -> bool:
    with open(path, "rb") as f:
        return f.read(5) == b"%PDF-"


def download(doc: str, dest: Path) -> None:
    tmp = dest.with_suffix(".part")
    with requests.get(PDF_URL.format(doc=doc), stream=True, timeout=60) as r:
        r.raise_for_status()
        with open(tmp, "wb") as f:
            for block in r.iter_content(1 << 16):
                f.write(block)
    if not is_pdf(tmp):  # e.g. a Git LFS pointer or an HTML error page
        tmp.unlink()
        raise ValueError(f"{doc}: response is not a PDF")
    tmp.replace(dest)


def main(all_docs: bool) -> int:
    PDF_DIR.mkdir(parents=True, exist_ok=True)

    ds = load_dataset(DATASET_ID, split="train")
    with open(DATA / "financebench.jsonl", "w") as f:
        for row in ds:
            f.write(json.dumps(row) + "\n")
    print(f"Saved {len(ds)} questions -> data/financebench.jsonl")

    docs = sorted(set(ds["doc_name"]))
    if all_docs:
        docs = sorted(set(docs) | set(list_all_docs()))
    failed = []
    for doc in tqdm(docs, desc="PDFs"):
        dest = PDF_DIR / f"{doc}.pdf"
        if dest.exists() and is_pdf(dest):
            continue
        for attempt in range(1, 4):  # raw.githubusercontent.com returns occasional 503s
            try:
                download(doc, dest)
                break
            except Exception as e:
                if attempt == 3:  # keep going; report at the end
                    failed.append((doc, str(e)))
                else:
                    time.sleep(2 * attempt)

    print(f"{len(docs) - len(failed)}/{len(docs)} PDFs present in data/pdfs/")
    for doc, err in failed:
        print(f"  FAILED {doc}: {err}")
    return 1 if failed else 0


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--all", action="store_true",
        help="download all 368 repo PDFs (distractor corpus), not just the 84 referenced ones",
    )
    sys.exit(main(parser.parse_args().all))
