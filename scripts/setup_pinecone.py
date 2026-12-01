"""Create (or verify) the Pinecone index described in a config. Safe to re-run.

Usage:
    python scripts/setup_pinecone.py --config configs/exp0_baseline.yaml

Needs PINECONE_API_KEY in .env. If the index exists, its dimension/metric are checked against the
config instead of creating a duplicate; a mismatch is an error (they can't be changed in place).
"""

import argparse
import os
import sys
import time
from pathlib import Path

import yaml
from dotenv import load_dotenv
from pinecone import Pinecone, ServerlessSpec

ROOT = Path(__file__).resolve().parents[1]


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--config", default=str(ROOT / "configs/exp0_baseline.yaml"))
    cfg = yaml.safe_load(open(ap.parse_args().config))["index"]

    load_dotenv(ROOT / ".env")
    key = os.environ.get("PINECONE_API_KEY")
    if not key:
        print("PINECONE_API_KEY is not set. Add it to .env (see .env.example).")
        return 1
    pc = Pinecone(api_key=key)

    name, dim, metric = cfg["pinecone_index"], cfg["dimension"], cfg["metric"]
    if pc.has_index(name):
        desc = pc.describe_index(name)
        if desc.dimension != dim or desc.metric != metric:
            print(f"Index '{name}' exists with dimension={desc.dimension}, metric={desc.metric}, "
                  f"but config wants dimension={dim}, metric={metric}. Use a new index name.")
            return 1
        print(f"Index '{name}' already exists with matching settings.")
    else:
        pc.create_index(
            name=name, dimension=dim, metric=metric,
            spec=ServerlessSpec(cloud=cfg["pinecone_cloud"], region=cfg["pinecone_region"]),
        )
        while not pc.describe_index(name).status["ready"]:
            time.sleep(1)
        print(f"Created index '{name}' (dimension={dim}, metric={metric}, "
              f"{cfg['pinecone_cloud']}/{cfg['pinecone_region']}).")

    stats = pc.Index(name).describe_index_stats()
    print(f"Vectors: {stats.total_vector_count}; namespaces: {dict(stats.namespaces) or 'none'}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
