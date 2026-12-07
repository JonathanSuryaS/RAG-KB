"""Experiment 3: keyword search (BM25) over the same chunks that are in Pinecone.

BM25 scores a chunk by the question words it contains:
  - each shared word adds points; rare words (e.g. "merchandise") add far more than common ones
    ("the", "of")
  - repeating a word helps, but less each time
  - long chunks get a small penalty, so a chunk does not win just by being long

Words are extracted once (in memory, on this machine) for every chunk of the config's corpus.
For each question, BM25 is then built over ONLY the chunks that pass the same company/year
filter used for Pinecone, so both searches look at the same reports. This matters: BM25 gives
more weight to words that are rare among the chunks it searches. Over all 84 reports the
company name ("Ulta", "Beauty") is rare and would dominate, although the filter already
limits the search to that company. Within the allowed reports the company name is everywhere
and counts for little, so the topic words ("merchandise", "inventories") decide.
"""

import re

from rank_bm25 import BM25Okapi

from .config import namespace_for
from .index import chunk_metadata
from .ingest import all_docs, load_chunks
from .schema import Chunk

_WORD = re.compile(r"[a-z0-9]+")
_INDEXES: dict[tuple[str, str], tuple[list[Chunk], list[dict], list[list[str]]]] = {}


def tokenize(text: str) -> list[str]:
    """Lowercase words and numbers: "Merchandise inventories, $104.2" ->
    ["merchandise", "inventories", "104", "2"]."""
    return _WORD.findall(text.lower())


def matches(flt: dict | None, meta: dict) -> bool:
    """Apply a Pinecone-style filter to one chunk's metadata, locally.
    Supports what our filters use: $and, $eq, $in, $gte, $lte."""
    if not flt:
        return True
    if "$and" in flt:
        return all(matches(f, meta) for f in flt["$and"])
    for field, cond in flt.items():
        value = meta.get(field)
        for op, target in cond.items():
            if op == "$eq" and value != target:
                return False
            if op == "$in" and value not in target:
                return False
            if op == "$gte" and not (value is not None and value >= target):
                return False
            if op == "$lte" and not (value is not None and value <= target):
                return False
    return True


def _index(cfg: dict) -> tuple[list[Chunk], list[dict], list[list[str]]]:
    """Load the chunks and their words once per chunk set (namespace) and corpus, then reuse."""
    key = (namespace_for(cfg), cfg["ingest"]["corpus"])
    if key not in _INDEXES:
        chunks = [c for doc in all_docs(key[1]) for c in load_chunks(doc, cfg)]
        _INDEXES[key] = (chunks, [chunk_metadata(c) for c in chunks],
                         [tokenize(c.text) for c in chunks])
    return _INDEXES[key]


def keyword_search(question: str, flt: dict | None, cfg: dict, k: int) -> list[tuple[Chunk, float]]:
    """Top-k chunks by BM25 score among the chunks that pass `flt`."""
    chunks, metas, words = _index(cfg)
    allowed = [i for i, m in enumerate(metas) if matches(flt, m)]
    if not allowed:
        return []
    bm25 = BM25Okapi([words[i] for i in allowed])  # word weights from the allowed reports only
    scores = bm25.get_scores(tokenize(question))
    best = sorted(range(len(allowed)), key=lambda j: (-scores[j], chunks[allowed[j]].chunk_id))[:k]
    return [(chunks[allowed[j]], float(scores[j])) for j in best]
