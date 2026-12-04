"""Add newer scores to runs that were scored before those scores existed.

Uses each run's saved predictions (no new search). Currently adds:
  - all_gold@5: every gold page is in the top 5 (see src/evaluate.py)

Updates, for every run in results/runs/:
  - predictions.jsonl   adds "all_gold_rank" to each question
  - metrics.json        recomputed with the new scores
  - results/results.csv new column(s) filled in for that run's rows

Usage:
    python scripts/rescore_runs.py
"""

import csv
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from src.evaluate import CSV_FIELDS, RESULTS, all_gold_rank, summarize  # noqa: E402


def main() -> None:
    splits = json.loads((ROOT / "data/splits.json").read_text())
    subsets = {"all": None, "heldout": set(splits["heldout"]), "debug": set(splits["debug"])}
    new_rows: dict[tuple[str, str], dict] = {}

    for run_dir in sorted((RESULTS / "runs").iterdir()):
        pred_file = run_dir / "predictions.jsonl"
        if not pred_file.exists():
            continue
        preds = [json.loads(line) for line in open(pred_file)]
        for p in preds:
            p["all_gold_rank"] = all_gold_rank(p["retrieved"], p["doc_name"], p["gold_pages"])
        with open(pred_file, "w") as f:
            for p in preds:
                f.write(json.dumps(p) + "\n")

        metrics = json.loads((run_dir / "metrics.json").read_text())
        for name, ids in subsets.items():
            metrics[name] = summarize([p for p in preds if ids is None or p["qid"] in ids],
                                      [1, 3, 5, 10], 10)
            new_rows[(run_dir.name, name)] = metrics[name]
        metrics["by_question_type"] = {
            t: summarize([p for p in preds if p["question_type"] == t], [1, 3, 5, 10], 10)
            for t in sorted({p["question_type"] for p in preds})
        }
        (run_dir / "metrics.json").write_text(json.dumps(metrics, indent=1))
        a = metrics["all"]
        print(f"{run_dir.name}: hit@5 {a['hit@5']:.3f}  all_gold@5 {a['all_gold@5']:.3f}  | "
              f"{a['multi_n']} multi-page questions: any page {a['multi_hit@5']:.3f}, "
              f"all pages {a['multi_all_gold@5']:.3f}")

    csv_path = RESULTS / "results.csv"
    rows = list(csv.DictReader(open(csv_path)))
    for r in rows:
        m = new_rows.get((r["run_id"], r["split"]))
        if m:
            r["all_gold@5"] = round(m["all_gold@5"], 4)
    with open(csv_path, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=CSV_FIELDS)
        w.writeheader()
        w.writerows({k: r.get(k, "") for k in CSV_FIELDS} for r in rows)
    print(f"Updated {csv_path.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
