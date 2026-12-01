"""Embeddings + indexes (LangChain).

- Dense: `HuggingFaceEmbeddings` (normalized) -> `PineconeVectorStore`.
  One Pinecone index; one namespace per ingest/embedding setup (see config.namespace_for).
  Vector IDs are the chunk IDs, so re-uploading overwrites instead of duplicating.
  A local manifest (indexes/uploaded/<namespace>.json) records which docs are uploaded so
  re-runs skip them. After upserting we wait until Pinecone's count matches: it is eventually
  consistent and an early query would silently search a partial index.
- Sparse: `BM25Retriever` over the same chunks, built locally (experiment 3, TODO).

Usage:
    python -m src.index --config configs/exp0_baseline.yaml --corpus referenced
    python -m src.index --config configs/exp0_baseline.yaml --corpus all
"""

import argparse
import json
import os
import time
from functools import cache

import torch
from dotenv import load_dotenv
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_pinecone import PineconeVectorStore
from pinecone import Pinecone
from tqdm import tqdm

from .config import CACHE, ROOT, load_config, namespace_for
from .ingest import all_docs, load_chunks
from .schema import Chunk


def device() -> str:
    if torch.backends.mps.is_available():
        return "mps"
    return "cuda" if torch.cuda.is_available() else "cpu"


@cache
def embeddings(model: str, query_instruction: str = "") -> HuggingFaceEmbeddings:
    return HuggingFaceEmbeddings(
        model_name=model,
        model_kwargs={"device": device()},
        encode_kwargs={"normalize_embeddings": True, "batch_size": 64},
        query_encode_kwargs={"normalize_embeddings": True, "prompt": query_instruction},
    )


def pinecone_index(cfg: dict):
    load_dotenv(ROOT / ".env")
    return Pinecone(api_key=os.environ["PINECONE_API_KEY"]).Index(cfg["index"]["pinecone_index"])


def vector_store(cfg: dict) -> PineconeVectorStore:
    idx = cfg["index"]
    return PineconeVectorStore(
        index=pinecone_index(cfg),
        embedding=embeddings(idx["embedding_model"], idx.get("query_instruction", "")),
        namespace=namespace_for(cfg),
        text_key="text",
    )


def chunk_metadata(c: Chunk) -> dict:
    return {
        "doc_name": c.doc_name, "company": c.company, "year": c.year, "doc_type": c.doc_type,
        "pages": [str(p) for p in c.pages],  # Pinecone list metadata must be strings
        "page_start": c.pages[0], "kind": c.kind, "in_benchmark": c.in_benchmark,
    }


def chunk_from_metadata(chunk_id: str, text: str, m: dict) -> Chunk:
    return Chunk(
        chunk_id=chunk_id, doc_name=m["doc_name"], company=m["company"], year=int(m["year"]),
        doc_type=m["doc_type"], pages=[int(p) for p in m["pages"]], text=text,
        in_benchmark=bool(m["in_benchmark"]), kind=m["kind"],
    )


def _manifest_path(cfg: dict):
    return CACHE / "uploaded" / f"{namespace_for(cfg)}.json"


def build_vector_store(cfg: dict, corpus: str) -> PineconeVectorStore:
    """Embed + upsert every doc in `corpus` not yet uploaded to this namespace."""
    store = vector_store(cfg)
    mpath = _manifest_path(cfg)
    manifest = json.loads(mpath.read_text()) if mpath.exists() else {}
    todo = [d for d in all_docs(corpus) if d not in manifest]
    print(f"namespace={namespace_for(cfg)}  uploaded={len(manifest)} docs  to upload={len(todo)}")

    batch = cfg["index"]["upsert_batch_size"]
    for doc in tqdm(todo, desc="embed+upsert"):
        chunks = load_chunks(doc, cfg)
        store.add_texts(
            texts=[c.text for c in chunks],
            metadatas=[chunk_metadata(c) for c in chunks],
            ids=[c.chunk_id for c in chunks],
            batch_size=batch,
            embedding_chunk_size=1000,
        )
        manifest[doc] = len(chunks)
        mpath.parent.mkdir(parents=True, exist_ok=True)
        mpath.write_text(json.dumps(manifest, indent=0, sort_keys=True))  # resume point

    wait_until_indexed(cfg, sum(manifest.values()))
    return store


def wait_until_indexed(cfg: dict, expected: int, timeout: int = 600) -> None:
    index, ns = pinecone_index(cfg), namespace_for(cfg)
    start = time.time()
    while True:
        ns_stats = index.describe_index_stats().namespaces.get(ns)
        count = ns_stats.vector_count if ns_stats else 0
        if count >= expected:
            print(f"Pinecone namespace {ns}: {count} vectors (expected {expected}). Ready.")
            return
        if time.time() - start > timeout:
            raise TimeoutError(f"namespace {ns} has {count}/{expected} vectors after {timeout}s")
        time.sleep(5)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--config", required=True)
    ap.add_argument("--corpus", choices=["referenced", "all"], default=None)
    args = ap.parse_args()
    cfg = load_config(args.config)
    build_vector_store(cfg, args.corpus or cfg["ingest"]["corpus"])


if __name__ == "__main__":
    main()
