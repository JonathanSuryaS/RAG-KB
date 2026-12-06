"""Make (and cache) the chunks for every report in a config's corpus, using several CPU cores.

Chunks are saved in indexes/chunks/<namespace>/<doc>.jsonl; reports already chunked are skipped.
Run this before `python -m src.index` when chunking is slow (table detection takes ~1-2 min per
report on one core).

Usage:
    python scripts/build_chunks.py --config configs/exp2b_tables_only.yaml --workers 6
"""

import argparse
import sys
import time
from concurrent.futures import ProcessPoolExecutor, as_completed
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from src.config import load_config  # noqa: E402
from src.ingest import all_docs, load_chunks  # noqa: E402


def _chunk_one(config_path: str, doc: str) -> tuple[str, int]:
    return doc, len(load_chunks(doc, load_config(config_path)))


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--config", required=True)
    ap.add_argument("--corpus", choices=["referenced", "all"], default=None)
    ap.add_argument("--workers", type=int, default=6)
    args = ap.parse_args()
    cfg = load_config(args.config)
    docs = all_docs(args.corpus or cfg["ingest"]["corpus"])
    start, total = time.time(), 0
    with ProcessPoolExecutor(max_workers=args.workers) as pool:
        futures = [pool.submit(_chunk_one, args.config, d) for d in docs]
        for i, fut in enumerate(as_completed(futures), 1):
            doc, n = fut.result()
            total += n
            print(f"{i}/{len(docs)} {doc}: {n} chunks ({time.time() - start:.0f}s)", flush=True)
    print(f"done: {len(docs)} reports, {total} chunks, {time.time() - start:.0f}s")


if __name__ == "__main__":
    main()
