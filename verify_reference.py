"""Compare reproducible trial outcomes while excluding host-dependent latency."""
import json
import sys
from pathlib import Path


def outcomes(path):
    rows = [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines()]
    result = {}
    for row in rows:
        key = (row["agent"], row["case"], row["repeat"])
        if key in result:
            raise ValueError(f"Duplicate trial {key}")
        result[key] = {field: value for field, value in row.items() if field != "latency_ms"}
    return result


if __name__ == "__main__":
    reference = Path(__file__).resolve().parent / "results/reference/trials.jsonl"
    actual = outcomes(Path(sys.argv[1]))
    expected = outcomes(reference)
    if actual != expected or len(actual) != 504:
        raise SystemExit("Reference trial outcomes differ.")
    print(f"Verified {len(actual)} paired trial records.")
