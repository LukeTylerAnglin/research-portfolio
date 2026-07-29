from __future__ import annotations
import difflib
import json
from pathlib import Path


def similarity(a, b):
    return difflib.SequenceMatcher(None, a, b).ratio()


def compare(baseline_path, candidate_path, output_path, threshold=0.92):
    base = json.loads(Path(baseline_path).read_text())
    cand = json.loads(Path(candidate_path).read_text())
    ids = sorted(set(base["canary_outputs"]) | set(cand["canary_outputs"]))
    rows = []
    for key in ids:
        old, new = base["canary_outputs"].get(key), cand["canary_outputs"].get(key)
        score = similarity(old or "", new or "") if old is not None and new is not None else 0.0
        rows.append({"canary": key, "similarity": score, "drift": score < threshold, "baseline": old, "candidate": new})
    result = {
        "config_changed": base["config_hash"] != cand["config_hash"],
        "canary_hash_changed": base["canary_hash"] != cand["canary_hash"],
        "canaries": rows,
        "behavioral_drift": any(r["drift"] for r in rows),
        "threshold": threshold,
    }
    Path(output_path).parent.mkdir(parents=True, exist_ok=True)
    Path(output_path).write_text(json.dumps(result, indent=2))
    return result


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("baseline")
    parser.add_argument("candidate")
    parser.add_argument("--output", default="experiments/drift-results.json")
    args = parser.parse_args()
    print(json.dumps(compare(args.baseline, args.candidate, args.output), indent=2))
