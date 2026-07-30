# Reproducibility Drift Detector

## Problem

LLM experiments can silently change when models, prompts, datasets, judges, or provider behavior change.

## Proposed solution

Create a canonical experiment manifest, hash declared inputs, run canaries, and report configuration drift separately from observed behavioral drift.

## Current status

Deterministic local pilot complete. The next version should run real providers or local models repeatedly and quantify false alarms and missed drift.

## Run

```bash
python3 src/pilot.py
python3 src/report.py
python3 -m pytest -q tests
```

## Pilot paper

[Read the short paper](../../papers/10-reproducibility-drift-detector.md) for the measured result, interpretation, and limitations.
