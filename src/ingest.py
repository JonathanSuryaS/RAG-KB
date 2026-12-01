"""PDF parsing + chunking.

Parsers (config `ingest.parser`):
  - pymupdf            plain page text via LangChain `PyMuPDFLoader` (baseline)
  - pdfplumber_tables  page text with tables extracted as markdown (experiment 2, TODO)

Chunkers (config `ingest.chunker`):
  - fixed        `RecursiveCharacterTextSplitter` measured in the embedding model's tokens.
                 Chunks never cross a page boundary, so each chunk has exactly one page (baseline).
  - table_aware  never splits a table; tables become their own chunks (experiment 2, TODO)

Chunks are cached in indexes/chunks/<namespace>/<doc>.jsonl so parsing runs once per setup.
"""

import json
import re
from dataclasses import asdict
from functools import cache

from langchain_community.document_loaders import PyMuPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from transformers import AutoTokenizer

from .config import CACHE, DATA, PDF_DIR, namespace_for
from .schema import Chunk

_NAME = re.compile(r"^(?P<company>.+?)_(?P<year>\d{4})(?:Q\d)?_(?P<type>[A-Za-z0-9]+)")
_NO_YEAR = re.compile(r"^(?P<company>[A-Z0-9]+)_(?P<type>8K)_dated-(?P<year>\d{4})")  # MCDONALDS


def doc_meta(doc_name: str) -> dict:
    """Company / year / type from the FinanceBench filename, e.g. 'AMCOR_2023Q2_10Q'."""
    m = _NAME.match(doc_name) or _NO_YEAR.match(doc_name)
    if not m:
        raise ValueError(f"Unrecognised doc name: {doc_name}")
    return {"company": m["company"], "year": int(m["year"]), "doc_type": m["type"]}


@cache
def benchmark_docs() -> frozenset[str]:
    with open(DATA / "financebench.jsonl") as f:
        return frozenset(json.loads(line)["doc_name"] for line in f)


def all_docs(corpus: str) -> list[str]:
    docs = sorted(p.stem for p in PDF_DIR.glob("*.pdf"))
    return [d for d in docs if d in benchmark_docs()] if corpus == "referenced" else docs


def parse_pdf(doc_name: str, parser: str) -> list[tuple[int, str]]:
    """Return [(page_number, page_text), ...] with 0-indexed pages, matching FinanceBench."""
    if parser != "pymupdf":
        raise NotImplementedError(parser)
    pages = PyMuPDFLoader(str(PDF_DIR / f"{doc_name}.pdf"), mode="page").load()
    return [(d.metadata["page"], d.page_content) for d in pages]


@cache
def _splitter(model: str, size: int, overlap: int) -> RecursiveCharacterTextSplitter:
    tok = AutoTokenizer.from_pretrained(model)
    return RecursiveCharacterTextSplitter.from_huggingface_tokenizer(
        tok, chunk_size=size, chunk_overlap=overlap
    )


def chunk_document(doc_name: str, pages: list[tuple[int, str]], cfg: dict) -> list[Chunk]:
    ing = cfg["ingest"]
    if ing["chunker"] != "fixed":
        raise NotImplementedError(ing["chunker"])
    splitter = _splitter(cfg["index"]["embedding_model"], ing["chunk_size"], ing["chunk_overlap"])
    meta = doc_meta(doc_name)
    chunks = []
    for page, text in pages:
        if not text.strip():
            continue
        for i, piece in enumerate(splitter.split_text(text)):
            chunks.append(Chunk(
                chunk_id=f"{doc_name}:{page:04d}:{i:02d}", doc_name=doc_name, pages=[page],
                text=piece, in_benchmark=doc_name in benchmark_docs(), **meta,
            ))
    return chunks


def load_chunks(doc_name: str, cfg: dict) -> list[Chunk]:
    """Chunks for one doc, from cache if present."""
    path = CACHE / "chunks" / namespace_for(cfg) / f"{doc_name}.jsonl"
    if path.exists():
        with open(path) as f:
            return [Chunk(**json.loads(line)) for line in f]
    chunks = chunk_document(doc_name, parse_pdf(doc_name, cfg["ingest"]["parser"]), cfg)
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(".part")
    with open(tmp, "w") as f:
        for c in chunks:
            f.write(json.dumps(asdict(c)) + "\n")
    tmp.replace(path)
    return chunks
