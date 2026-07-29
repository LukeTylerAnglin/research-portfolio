from __future__ import annotations

import json
from pathlib import Path


def write_report(bench_path, predictor_path, output_path):
    bench = json.loads(Path(bench_path).read_text())
    pred = json.loads(Path(predictor_path).read_text())
    speedups = [r["sdpa_speedup"] for r in bench["records"]]
    best = max(bench["records"], key=lambda r: r["sdpa_speedup"])
    text = f"""# Pilot report: Attention Regime Predictor

## Claim status

This is a local CPU pilot, not a GPU or production benchmark. Results are measured on the machine recorded in `attention-pilot.json` and should not be generalized beyond the tested shapes.

## Hypothesis

A workload-aware selector can choose the faster exact attention implementation for unseen workload shapes.

## Pilot result

- Benchmark rows: {len(bench['records'])}
- Median SDPA speedup over manual attention: {sum(speedups) / len(speedups):.2f}x
- Largest observed SDPA speedup: {best['sdpa_speedup']:.2f}x at batch={best['batch']}, sequence={best['seq']}
- Maximum numerical difference observed: {max(r['max_abs_error'] for r in bench['records']):.3g}
- Held-out selector accuracy: {pred['accuracy']:.0%} on {pred['test_rows']} rows

## Interpretation

The pilot establishes the measurement harness and shows whether the two local implementations differ under the tested shapes. It does not establish novelty. The next experiment needs more workload shapes, repeated machine states, GPU measurements when available, and a held-out generalization protocol.

## Reproduction

```bash
python3 src/attention_benchmark.py --output experiments/attention-pilot.json
python3 src/predictor.py --input experiments/attention-pilot.json --output experiments/predictor-pilot.json
```

## Limitations

The pilot uses a small CPU workload, a small training set for the predictor, and only two backends. Timing is sensitive to thread scheduling and machine load. No kernel-level hardware counters were collected.
"""
    Path(output_path).write_text(text)


if __name__ == "__main__":
    write_report("experiments/attention-pilot.json", "experiments/predictor-pilot.json", "report.md")
