# Error analysis

_To be filled after the experiments. Source: `results/runs/<run_id>/predictions.jsonl`, analysed in `notebooks/`._

## Failure buckets

Each failed test question is assigned to exactly one bucket, taking the first stage that failed:

| Bucket | Definition | Count (final run) | Example |
|---|---|---|---|
| Retrieval: wrong document | The gold doc is not in the top-k | – | |
| Retrieval: wrong page | Right doc, but the gold page is not in the top-k | – | |
| Parsing | The gold page was retrieved, but the table text is garbled or split | – | |
| Multi-step calculation | The right numbers were retrieved, but the arithmetic is wrong | – | |
| Cross-table lookup | The answer needs values from more than one table or page | – | |
| GAAP vs non-GAAP | The wrong measure was used (e.g. adjusted vs reported) | – | |
| Period / unit confusion | Wrong fiscal year or quarter, or a thousands/millions mix-up | – | |
| Judge disagreement | The answer is actually correct but was scored wrong | – | |

## Findings

_pending_
