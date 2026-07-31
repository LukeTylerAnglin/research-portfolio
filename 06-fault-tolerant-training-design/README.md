# Counterfactual Attention Stability Warnings

## Problem

Attention visualizations can be mistaken for causal explanations even when attention and output sensitivity disagree.

## Proposed solution

Compare attention with gradient saliency and token-masking effects, then warn when the top attention token has a small counterfactual effect.

## Current status

Synthetic local pilot and interactive HTML explorer. The next version needs multiple seeds, real small language models, and a user comprehension study.

## Run

```bash
python3 src/toy_attention.py
python3 src/make_explorer.py
python3 src/report.py
```

## Artifact locations

- [Source](src/)
- [Research brief](research-brief.md) and [citations](CITATIONS.md)
- [Experiment output](experiments/)
- [Measured report](report.md)
- [Interactive explorer](figures/attention-stability-explorer.html)
- [Markdown paper](../papers/06-counterfactual-attention-stability.md)
- [PDF paper](../output/pdf/06-counterfactual-attention-stability.pdf)
- [LaTeX source](../papers/latex/06-counterfactual-attention-stability.tex)
