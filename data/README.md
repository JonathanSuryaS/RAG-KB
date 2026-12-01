# data/

Everything in this folder except this README is gitignored.

| Path | Contents | Produced by |
|---|---|---|
| `financebench.jsonl` | The 150-question open sample from `PatronusAI/financebench` (CC-BY-NC-4.0) | `scripts/download_data.py` |
| `pdfs/` | Only the filings referenced by those 150 questions, from github.com/patronus-ai/financebench | `scripts/download_data.py` |
| `splits.json` | Fixed dev/test question IDs (seeded), used so tuning never touches the reported split | `scripts/make_splits.py` |

Fields in each dataset row that we use: `question`, `answer` (reference), `evidence`
(evidence text + gold page), `doc_name`, `company`, `question_type`.
