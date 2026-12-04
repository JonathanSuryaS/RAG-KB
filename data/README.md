# data/

Everything in this folder except this README is gitignored.

| Path | Contents | Produced by |
|---|---|---|
| `financebench.jsonl` | The 150-question open sample from `PatronusAI/financebench` (CC-BY-NC-4.0) | `scripts/download_data.py` |
| `pdfs/` | All 368 filings from github.com/patronus-ai/financebench (697 MB, ~54k pages). 84 of them (~12k pages) are referenced by the questions; the other 284 are distractors, mostly the same companies in other years/filing types. Config `ingest.corpus` picks `referenced` or `all`. | `scripts/download_data.py --all` (omit `--all` for the 84 only) |
| `splits.json` | Question IDs for the 21 practice ("debug") and 129 heldout questions; all 150 are reported | `scripts/make_splits.py` |

Label check (`scripts/check_data.py`): `evidence_page_num` is a **0-indexed** PDF page
(PyMuPDF indexing), and all 189 evidence items match their gold page's text.

Fields in each dataset row that we use: `question`, `answer` (reference), `evidence`
(evidence text + gold page), `doc_name`, `company`, `question_type`.
