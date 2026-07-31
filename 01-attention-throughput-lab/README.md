# Attention Regime Predictor

## Problem

The fastest exact attention implementation can depend on workload shape and hardware. A single benchmark number hides those regime changes.

## Proposed solution

Benchmark two exact implementations, then train a small workload-aware selector to predict which is faster for held-out shapes.

## Current status

Local CPU MVP and pilot harness. The pilot is evidence that the experiment runs, not evidence of a publishable result or novelty.

## Run

```bash
python3 src/attention_benchmark.py
python3 src/predictor.py
python3 src/report.py
```

See [`report.md`](report.md) after running the pilot. All timing claims must be taken from the generated JSON files in [`experiments/`](experiments/).

## Artifact locations

- [Source and tests](src/)
- [Research brief](research-brief.md) and [citations](CITATIONS.md)
- [Experiment outputs](experiments/)
- [Measured report](report.md)
- [Markdown paper](../papers/01-attention-regime-predictor.md)
- [PDF paper](../output/pdf/01-attention-regime-predictor.pdf)
- [LaTeX source](../papers/latex/01-attention-regime-predictor.tex)
