"""Embeddings + indexes.

- Dense: sentence-transformers model -> FAISS (inner product on normalized vectors).
- Sparse: rank_bm25 over the same chunks (built only when `index.bm25: true`).

Indexes are cached under indexes/<hash of ingest+index config> so experiments that only
change retrieval do not re-embed.
"""

from .schema import Chunk


class DenseIndex:
    def __init__(self, model_name: str): ...
    def build(self, chunks: list[Chunk]) -> None: raise NotImplementedError
    def search(self, query: str, k: int) -> list[tuple[int, float]]: raise NotImplementedError


class BM25Index:
    def build(self, chunks: list[Chunk]) -> None: raise NotImplementedError
    def search(self, query: str, k: int) -> list[tuple[int, float]]: raise NotImplementedError
