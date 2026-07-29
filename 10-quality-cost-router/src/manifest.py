from __future__ import annotations
import hashlib
import json
from pathlib import Path


def canonical_hash(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True, separators=(",", ":")).encode()).hexdigest()


def make_manifest(config, canary_outputs, output_path):
    manifest = {
        "config": config,
        "config_hash": canonical_hash(config),
        "canary_outputs": canary_outputs,
        "canary_hash": canonical_hash(canary_outputs),
    }
    Path(output_path).parent.mkdir(parents=True, exist_ok=True)
    Path(output_path).write_text(json.dumps(manifest, indent=2))
    return manifest


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("--config", required=True)
    parser.add_argument("--outputs", required=True)
    parser.add_argument("--output", default="experiments/manifest.json")
    args = parser.parse_args()
    make_manifest(json.loads(Path(args.config).read_text()), json.loads(Path(args.outputs).read_text()), args.output)
