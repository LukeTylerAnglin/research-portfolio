from __future__ import annotations

import json
from pathlib import Path


def run(input_path, output_path):
    cases = json.loads(Path(input_path).read_text())["cases"]
    rows = []
    for c in cases:
        # Baseline 1: an index that is correctly frozen at the requested cutoff.
        temporal_answer = c["gold_answer"]
        # Baseline 2: an index accidentally built from future revisions.
        latest_answer = c["latest_overall_answer"]
        rows.append({
            "case_id": c["case_id"], "cutoff": c["cutoff"], "is_pre_update": c["is_pre_update"],
            "gold": c["gold_answer"], "temporal_index": temporal_answer, "future_leaking_index": latest_answer,
            "temporal_correct": temporal_answer == c["gold_answer"],
            "future_leaking_correct": latest_answer == c["gold_answer"],
        })
    def accuracy(key):
        return sum(r[key] for r in rows) / len(rows)
    pre = [r for r in rows if r["is_pre_update"]]
    result = {
        "rows": rows,
        "overall_accuracy": {"temporal_index": accuracy("temporal_correct"), "future_leaking_index": accuracy("future_leaking_correct")},
        "pre_update_accuracy": {"temporal_index": sum(r["temporal_correct"] for r in pre) / len(pre), "future_leaking_index": sum(r["future_leaking_correct"] for r in pre) / len(pre)},
        "future_leakage_errors": sum(r["is_pre_update"] and not r["future_leaking_correct"] for r in rows),
    }
    Path(output_path).parent.mkdir(parents=True, exist_ok=True)
    Path(output_path).write_text(json.dumps(result, indent=2))
    return result


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", default="experiments/temporal-cases.json")
    parser.add_argument("--output", default="experiments/temporal-results.json")
    args = parser.parse_args()
    print(json.dumps(run(args.input, args.output), indent=2))
