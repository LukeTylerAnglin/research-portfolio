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

## Artifact locations

- [Source](src/)
- [Research brief](research-brief.md) and [citations](CITATIONS.md)
- [Fixtures](fixtures/)
- [Experiment outputs](experiments/)
- [Measured report](report.md)
- [Markdown paper](../papers/03-revision-time-evaluation.md)
- [PDF paper](../output/pdf/03-revision-time-evaluation.pdf)
- [LaTeX source](../papers/latex/03-revision-time-evaluation.tex)
