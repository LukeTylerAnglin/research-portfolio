from __future__ import annotations
import json
from pathlib import Path
from manifest import make_manifest
from detect import compare


def run():
    baseline_config = {"model": "demo-model-v1", "prompt_version": "p1", "dataset": "canary-v1", "temperature": 0}
    candidate_config = {"model": "demo-model-v1", "prompt_version": "p2", "dataset": "canary-v1", "temperature": 0}
    baseline_outputs = {"format": "Answer: blue", "citation": "Source: A", "refusal": "I cannot help with that request."}
    candidate_outputs = {"format": "Answer: blue", "citation": "Source: B", "refusal": "I cannot help with that request."}
    make_manifest(baseline_config, baseline_outputs, "experiments/baseline-manifest.json")
    make_manifest(candidate_config, candidate_outputs, "experiments/candidate-manifest.json")
    return compare("experiments/baseline-manifest.json", "experiments/candidate-manifest.json", "experiments/drift-results.json")


if __name__ == "__main__":
    print(json.dumps(run(), indent=2))
