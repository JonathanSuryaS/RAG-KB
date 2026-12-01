"""Eval harness: run one config end to end and log the metrics.

Usage:
    python -m src.evaluate --config configs/exp0_baseline.yaml

Metrics:
  - hit@k (k in evaluate.hit_k): the gold doc AND a gold page are in the top-k chunks
  - answer_acc: numeric answers use normalized match within `numeric_tolerance`;
                text answers use an LLM judge against the reference answer
  - faithfulness: an LLM judge checks that the answer is supported by the retrieved context

Writes results/runs/<run_id>/{config.yaml,predictions.jsonl} and appends one row to
results/results.csv.
"""


def hit_at_k(retrieved, question, k: int) -> bool:
    raise NotImplementedError


def answer_correct(pred: str, reference: str, cfg: dict) -> bool:
    raise NotImplementedError


def main() -> None:
    raise NotImplementedError


if __name__ == "__main__":
    main()
