"""Retrieval strategies (config `retrieve.*`), built from LangChain retrievers.

- mode: dense | hybrid (experiment 3)
    hybrid = meaning search (Pinecone) + keyword search (BM25, see keyword_search.py), each
    returning `hybrid_fetch_k` candidates, merged with Reciprocal Rank Fusion (RRF):
        score(chunk) = sum over the two lists of 1 / (rrf_k + rank in that list)
    A chunk ranked high in both lists wins. Ranks are used, not raw scores, because the two
    searches score on different scales (~0.75 vs ~17). LangChain's EnsembleRetriever does the
    same merge, but its BM25 side cannot apply our per-question company/year filter without
    rebuilding the index for every question, so the merge is written out here.
- metadata_filter: none | company | company_year (experiment 1, see query_filter.py)
    The company/year comes from the question text, not from the gold label;
    using the gold doc_name would leak the answer.
- separate_tables (default false, needs table-aware chunks): search table chunks and text chunks
    separately (Pinecone filter on the `kind` label), then alternate them: table, text, table...
    starting with the list whose best match scores higher (article idea A3)
- reranker: none | a cross-encoder model name, e.g. BAAI/bge-reranker-base. A cross-encoder reads
    the question and one chunk TOGETHER and scores how well that chunk answers the question; more
    accurate than comparing embeddings, but slower, so it only reorders a shortlist of
    `rerank_fetch_k` candidates (experiment 4). Scores are cached in indexes/rerank_scores/.
- rerank_fusion: none | rrf. "rrf" merges the reranker's ranking with the original ranking
    (Reciprocal Rank Fusion, constant rerank_rrf_k, default 60) instead of replacing it
- metadata filters are passed to Pinecone as a query filter
- clean_query: none | instructions | instructions_company (see query_clean.py): the text that
    is SEARCHED; the company/year filter always reads the original question
    | rewrite | rewrite_plus (step 3a, see query_rewrite.py; model: retrieve.rewrite_model):
    rewrite       search AND rerank with the LLM's rewrite of the question into filing terms
    rewrite_plus  candidates from the cleaned question AND the rewrite (merged by rank, RRF);
                  the reranker judges against the cleaned question
- one_chunk_per_page (default false): fetch `fetch_k` candidates, keep the best chunk per page, up to top_k

The corpus (`ingest.corpus`) is also applied as a filter: `referenced` restricts search to the
84 docs that FinanceBench questions use; `all` searches all 368 (incl. distractors).
"""

import hashlib
from functools import cache

from langchain_pinecone import PineconeVectorStore
from sentence_transformers import CrossEncoder

from .index import chunk_from_metadata
from .keyword_search import keyword_search
from .query_clean import clean_query
from .query_rewrite import rewrite
from .query_filter import company_year_filter
from .schema import Question, Retrieved


def build_filter(question: Question, cfg: dict) -> dict | None:
    clauses = []
    if cfg["ingest"]["corpus"] == "referenced":
        clauses.append({"in_benchmark": {"$eq": True}})
    mode = cfg["retrieve"]["metadata_filter"]
    if mode in ("company", "company_year"):
        # Uses the question text only (company and year named in it), never the answer key.
        clauses += company_year_filter(question.question, use_year=(mode == "company_year"))
    elif mode != "none":
        raise NotImplementedError(mode)
    if not clauses:
        return None
    return clauses[0] if len(clauses) == 1 else {"$and": clauses}


def _with(flt: dict | None, clause: dict) -> dict:
    """Add one more condition to a Pinecone filter."""
    return clause if not flt else {"$and": [flt, clause]}


def _interleave(a: list[tuple], b: list[tuple]) -> list[tuple]:
    """a[0], b[0], a[1], b[1], ... (a goes first). Leftovers of the longer list go at the end."""
    out = []
    for i in range(max(len(a), len(b))):
        out += [x for x in (a[i:i + 1] + b[i:i + 1])]
    return out


@cache
def _cross_encoder(model: str) -> CrossEncoder:
    from .index import device
    return CrossEncoder(model, max_length=512, device=device())


_SCORE_CACHE: dict[str, dict[str, float]] = {}


def _cache_file(model: str):
    from .config import CACHE
    return CACHE / "rerank_scores" / (model.replace("/", "__") + ".jsonl")


def _cached_scores(model: str) -> dict[str, float]:
    """Every (question text, chunk) score this reranker has computed before, loaded once.
    The reranker only depends on the two texts, so a score never changes and can be reused:
    trying new ways to combine scores then takes minutes instead of rerunning the model."""
    if model not in _SCORE_CACHE:
        path, scores = _cache_file(model), {}
        if path.exists():
            with open(path) as f:
                for line in f:
                    key, value = line.rstrip("\n").rsplit("\t", 1)
                    scores[key] = float(value)
        _SCORE_CACHE[model] = scores
    return _SCORE_CACHE[model]


def _rerank_scores(query: str, chunks: list, model: str) -> list[float]:
    cache, path = _cached_scores(model), _cache_file(model)
    keys = [hashlib.sha1(f"{query}\x00{c.chunk_id}".encode()).hexdigest() for c in chunks]
    missing = [i for i, k in enumerate(keys) if k not in cache]
    if missing:
        new = _cross_encoder(model).predict([(query, chunks[i].text) for i in missing],
                                            batch_size=32, show_progress_bar=False)
        path.parent.mkdir(parents=True, exist_ok=True)
        with open(path, "a") as f:
            for i, s in zip(missing, new):
                cache[keys[i]] = float(s)
                f.write(f"{keys[i]}\t{float(s)}\n")
    return [cache[k] for k in keys]


def _rerank(query: str, candidates: list[tuple], model: str, fusion: str, rrf_k: int) -> list[tuple]:
    """Re-score every candidate with a cross-encoder, best first.
    fusion "none": sort by the reranker score alone.
    fusion "rrf":  merge the reranker's ranking with the ranking the candidates came in (meaning
                   search, or hybrid), using Reciprocal Rank Fusion: 1/(rrf_k + rank) from each."""
    if not candidates:
        return candidates
    scores = _rerank_scores(query, [c for c, _, _ in candidates], model)
    by_reranker = sorted(range(len(candidates)), key=lambda i: (-scores[i], candidates[i][0].chunk_id))
    rr_rank = {i: r for r, i in enumerate(by_reranker, 1)}
    out = []
    for i, (c, _, d) in enumerate(candidates):
        detail = {**(d or {}), "before_rerank": i + 1, "reranker_rank": rr_rank[i],
                  "reranker_score": round(scores[i], 4)}
        if fusion == "rrf":
            final = 1 / (rrf_k + rr_rank[i]) + 1 / (rrf_k + i + 1)
        elif fusion == "none":
            final = scores[i]
        else:
            raise NotImplementedError(fusion)
        out.append((c, float(final), detail))
    return sorted(out, key=lambda e: (-e[1], e[0].chunk_id))


def _rrf(lists: list[list], rrf_k: int) -> list[tuple]:
    """Merge ranked lists of chunks with Reciprocal Rank Fusion.
    Returns [(chunk, rrf_score, {"dense": rank, "keyword": rank}), ...], best first."""
    merged: dict[str, list] = {}
    for name, ranked in lists:
        for rank, chunk in enumerate(ranked, 1):
            entry = merged.setdefault(chunk.chunk_id, [chunk, 0.0, {}])
            entry[1] += 1 / (rrf_k + rank)
            entry[2][name] = rank
    # ties (e.g. dense #1 vs keyword #1) are broken by best single rank, then chunk id
    return sorted((tuple(e) for e in merged.values()),
                  key=lambda e: (-e[1], min(e[2].values()), e[0].chunk_id))


def search_texts(question: str, cfg: dict) -> dict:
    """The text(s) used for searching and for the reranker, per retrieve.clean_query.
    {"search": [texts searched; >1 = several searches merged], "rerank": text, "rewrite": dict|None}"""
    r = cfg["retrieve"]
    mode = r.get("clean_query", "none")
    if mode not in ("rewrite", "rewrite_plus"):
        q = clean_query(question, mode)
        return {"search": [q], "rerank": q, "rewrite": None}
    cleaned = clean_query(question, "instructions")
    rw = rewrite(question, r["rewrite_model"])
    if rw is None:  # unusable LLM reply: behave like the current best setup
        return {"search": [cleaned], "rerank": cleaned, "rewrite": None}
    if mode == "rewrite":
        return {"search": [rw["search_query"]], "rerank": rw["search_query"], "rewrite": rw}
    return {"search": [cleaned, rw["search_query"]], "rerank": cleaned, "rewrite": rw}


def retrieve(question: Question, store: PineconeVectorStore, cfg: dict) -> list[Retrieved]:
    r = cfg["retrieve"]
    if r["mode"] not in ("dense", "hybrid"):
        raise NotImplementedError(f"mode={r['mode']}")
    flt = build_filter(question, cfg)  # from the ORIGINAL question
    texts = search_texts(question.question, cfg)
    query = texts["search"][0]  # the text we search with (rewrite_plus: also texts["search"][1])
    # one_chunk_per_page: fetch extra candidates, then keep only the best-scoring chunk of each
    # page, so one page cannot fill several of the top slots.
    per_page = r.get("one_chunk_per_page", False)

    def dense_search(k: int, extra_filter: dict | None = None) -> list[tuple]:
        f = _with(flt, extra_filter) if extra_filter else flt
        return [(chunk_from_metadata(doc.id, doc.page_content, doc.metadata), float(s), None)
                for doc, s in store.similarity_search_with_score(query, k=k, filter=f)]

    rerank = r.get("reranker", "none") != "none"
    if r["mode"] == "dense":
        fetch_k = r.get("fetch_k", r["top_k"]) if per_page else r["top_k"]
        if rerank:
            fetch_k = r["rerank_fetch_k"]
        if r.get("separate_tables", False):
            tables = dense_search(fetch_k, {"kind": {"$eq": "table"}})
            texts = dense_search(fetch_k, {"kind": {"$eq": "text"}})
            first, second = (tables, texts) if (tables[:1] and (not texts or tables[0][1] >= texts[0][1])) else (texts, tables)
            candidates = [(c, s, {"list": c.kind}) for c, s, _ in _interleave(first, second)]
        elif len(texts["search"]) > 1:
            # rewrite_plus: one search per text, merged by rank (RRF); keep the top fetch_k
            lists = []
            for name, text in zip(("cleaned", "rewrite"), texts["search"]):
                hits = store.similarity_search_with_score(text, k=fetch_k, filter=flt)
                lists.append((name, [chunk_from_metadata(d.id, d.page_content, d.metadata) for d, _ in hits]))
            candidates = _rrf(lists, r.get("rrf_k", 60))[:fetch_k]
        else:
            candidates = dense_search(fetch_k)
    else:  # hybrid
        fetch_k = r["hybrid_fetch_k"]
        dense = [chunk_from_metadata(doc.id, doc.page_content, doc.metadata)
                 for doc, _ in store.similarity_search_with_score(query, k=fetch_k, filter=flt)]
        keyword = [c for c, _ in keyword_search(query, flt, cfg, fetch_k)]
        candidates = _rrf([("dense", dense), ("keyword", keyword)], r["rrf_k"])

    if rerank:
        candidates = _rerank(texts["rerank"], candidates, r["reranker"], r.get("rerank_fusion", "none"),
                             r.get("rerank_rrf_k", 60))

    out, seen = [], set()
    for chunk, score, detail in candidates:
        page = (chunk.doc_name, tuple(chunk.pages))
        if per_page and page in seen:
            continue
        seen.add(page)
        out.append(Retrieved(chunk=chunk, score=score, rank=len(out) + 1, detail=detail))
        if len(out) == r["top_k"]:
            break
    return out
