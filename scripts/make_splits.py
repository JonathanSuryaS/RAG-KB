"""Create the question split ONCE. Do not regenerate after results exist.

Protocol (see README "Evaluation protocol"):
  - All 150 questions are reported.
  - "debug" questions are the only ones we inspect while building/tuning: 20 picked at random
    (stratified by question_type, seed 42) plus those in INSPECTED.
  - Results are also reported on the other 129 ("heldout"), which are not inspected
    individually before the final error analysis.

Usage:
    python scripts/make_splits.py
"""

import json
import random
import sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "data/splits.json"
SEED = 42
N_DEBUG = 20
# Drawn as heldout, but inspected in detail during the baseline, so moved to debug (2026-12-03).
INSPECTED = ["financebench_id_03029"]  # 3M FY2018 capex


def main() -> int:
    if OUT.exists():
        print(f"{OUT.relative_to(ROOT)} already exists; refusing to overwrite.")
        return 1
    rows = [json.loads(line) for line in open(ROOT / "data/financebench.jsonl")]

    by_type = defaultdict(list)
    for r in rows:
        by_type[r["question_type"]].append(r["financebench_id"])

    rng = random.Random(SEED)
    types = sorted(by_type)
    quotas = {t: N_DEBUG // len(types) for t in types}
    for t in types[: N_DEBUG % len(types)]:
        quotas[t] += 1

    debug = []
    for t in types:
        ids = sorted(by_type[t])
        rng.shuffle(ids)
        debug += ids[: quotas[t]]
    debug += [q for q in INSPECTED if q not in debug]
    debug_set = set(debug)
    heldout = [r["financebench_id"] for r in rows if r["financebench_id"] not in debug_set]

    json.dump(
        {"seed": SEED, "debug": sorted(debug), "heldout": heldout, "debug_quota": quotas,
         "inspected": INSPECTED},
        open(OUT, "w"),
        indent=1,
    )
    print(f"debug={len(debug)} {quotas}  heldout={len(heldout)} -> {OUT.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
