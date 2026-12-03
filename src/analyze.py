"""Compute descriptive statistics for a two-column CSV input."""
import argparse
import csv
import json
import statistics
from pathlib import Path


def analyze(values):
    if not values:
        raise ValueError("No samples")
    return {
        "count": len(values),
        "mean": statistics.mean(values),
        "stddev": statistics.pstdev(values),
        "min": min(values),
        "max": max(values),
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--config", default="config/experiment.json")
    args = parser.parse_args()
    cfg = json.loads(Path(args.config).read_text(encoding="utf-8"))
    with Path(cfg["input"]).open(encoding="utf-8", newline="") as stream:
        values = [float(row["value"]) * cfg["scale"] for row in csv.DictReader(stream)]
    result = analyze(values)
    output = Path(cfg["output"])
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(result, sort_keys=True))


if __name__ == "__main__":
    main()
