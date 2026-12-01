"""Config loading and shared paths."""

import hashlib
import json
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
PDF_DIR = DATA / "pdfs"
CACHE = ROOT / "indexes"  # gitignored: chunk caches + upload manifests


def load_config(path: str | Path) -> dict:
    with open(path) as f:
        return yaml.safe_load(f)


def namespace_for(cfg: dict) -> str:
    """Pinecone namespace: everything that changes the stored vectors (not retrieval settings).

    The corpus is NOT part of it: all docs share a namespace and the 84-doc corpus is a
    metadata filter (`in_benchmark`), so both corpus sizes reuse the same vectors.
    """
    ing, idx = cfg["ingest"], cfg["index"]
    key = {k: ing[k] for k in ("parser", "chunker", "chunk_size", "chunk_overlap")}
    key["embedding_model"] = idx["embedding_model"]
    digest = hashlib.sha1(json.dumps(key, sort_keys=True).encode()).hexdigest()[:8]
    return f"{ing['chunker']}-{ing['chunk_size']}-{ing['chunk_overlap']}-{digest}"
