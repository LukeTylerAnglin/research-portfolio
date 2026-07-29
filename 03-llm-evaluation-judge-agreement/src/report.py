from __future__ import annotations
import json
from pathlib import Path


def write_report(result_path, output_path):
    r = json.loads(Path(result_path).read_text())
    text = f"""# Pilot report: Revision-Time Evaluation

## Claim status

This pilot uses a deliberately small synthetic revision fixture. It validates the temporal benchmark construction and leakage analysis; it is not a Wikipedia-scale or language-model evaluation.

## Hypothesis

A benchmark that preserves revision timestamps can expose future-data leakage that a static snapshot hides.

## Pilot result

- Cases: {len(r['rows'])}
- Temporal index accuracy: {r['overall_accuracy']['temporal_index']:.0%}
- Future-leaking index accuracy overall: {r['overall_accuracy']['future_leaking_index']:.0%}
- Future-leaking index accuracy before the update: {r['pre_update_accuracy']['future_leaking_index']:.0%}
- Pre-update leakage errors: {r['future_leakage_errors']}

## Interpretation

The synthetic fixture behaves as designed: a future-aware index answers with later revisions even when the requested cutoff predates the update. The next research step is to replace the fixture with a licensed, timestamped Wikipedia sample and test retrieval or language-model systems under temporal splits.

## Reproduction

```bash
python3 src/build_temporal.py
python3 src/evaluate.py
```

## Limitations

The fixture contains three fictional articles and two revisions per article. The pilot does not measure model memorization, retrieval quality, or real-world knowledge drift.
"""
    Path(output_path).write_text(text)


if __name__ == "__main__":
    write_report("experiments/temporal-results.json", "report.md")
