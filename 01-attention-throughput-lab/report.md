# Pilot report: Attention Regime Predictor

## Claim status

This is a local CPU pilot, not a GPU or production benchmark. Results are measured on the machine recorded in `attention-pilot.json` and should not be generalized beyond the tested shapes.

## Hypothesis

A workload-aware selector can choose the faster exact attention implementation for unseen workload shapes.

## Pilot result

- Benchmark rows: 8
- Median SDPA speedup over manual attention: 1.96x
- Largest observed SDPA speedup: 2.73x at batch=1, sequence=32
- Maximum numerical difference observed: 5.36e-07
- Held-out selector accuracy: 100% on 2 rows

## Interpretation

The pilot establishes the measurement harness and shows whether the two local implementations differ under the tested shapes. It does not establish novelty. The next experiment needs more workload shapes, repeated machine states, GPU measurements when available, and a held-out generalization protocol.

## Reproduction

```bash
python3 src/attention_benchmark.py --output experiments/attention-pilot.json
python3 src/predictor.py --input experiments/attention-pilot.json --output experiments/predictor-pilot.json
```

## Limitations

The pilot uses a small CPU workload, a small training set for the predictor, and only two backends. Timing is sensitive to thread scheduling and machine load. No kernel-level hardware counters were collected.
