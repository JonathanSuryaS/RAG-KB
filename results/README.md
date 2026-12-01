# results/

- `results.csv`: one row per run (committed). Columns: `run_id, timestamp, config, git_commit,
  split, n_questions, hit@1, hit@3, hit@5, hit@10, answer_acc, faithfulness, notes`.
- `runs/<run_id>/`: per-run artifacts (gitignored): the resolved config, per-question
  predictions (`predictions.jsonl`: retrieved chunk IDs + pages, answer, cited pages,
  scores). The error analysis notebooks read from here.

A run is reproducible from its config and git commit: same seed + same config gives the same metrics.
