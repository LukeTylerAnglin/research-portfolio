# Revision-Time Evaluation

## Problem

Static benchmarks can hide future-data leakage and cannot measure whether a system answers according to a historical knowledge cutoff.

## Proposed solution

Build a revision-aware benchmark that creates cases from timestamped article versions and evaluates cutoff-correct versus future-leaking indices.

## Current status

Synthetic pilot complete. The next credible version requires a small real Wikimedia sample, provenance metadata, and a retrieval/model evaluation.

## Run

```bash
python3 src/build_temporal.py
python3 src/evaluate.py
python3 src/report.py
```

## Pilot paper

[Read the short paper](../../papers/03-revision-time-evaluation.md) for the measured result, interpretation, and limitations.
