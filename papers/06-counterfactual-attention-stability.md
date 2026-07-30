# Counterfactual Attention Stability: A Warning Pilot for Misleading Attention Visualizations

**Author:** Luke Anglin<br>
**Status:** Independent pilot paper; not peer-reviewed<br>
**Date:** July 2026

## Abstract

Attention visualizations are easy to read as explanations even when the most attended token is not the token that most affects a model’s output. This pilot builds a small synthetic attention classifier and compares attention weights, gradient saliency, and token-masking effects. The model assigns a near-certain probability to its predicted class, and the token receiving the most attention is `near`. However, masking `cobalt` produces the largest output change. The resulting disagreement triggers a stability warning. The experiment demonstrates a concrete diagnostic artifact: high confidence and high attention concentration do not, by themselves, establish that the highlighted token is causally important. The pilot is a mechanism test, not evidence about frontier models or a validated human-facing explanation method.

## 1. Research question

Can a tool warn when the token receiving the most attention differs from the token with the largest counterfactual output effect?

The goal is not to prove that attention is never useful. It is to prevent a visualization from silently presenting attention as a causal explanation when a simple intervention tells a different story.

## 2. Method

The pilot used a five-token synthetic example: `amber`, `beacon`, `near`, `cobalt`, and `river`. A small custom attention classifier produced a class prediction and three inspection signals:

1. Attention weights over tokens.
2. Gradient-based saliency.
3. The change in predicted probability after masking each token.

The warning rule fired when the highest-attention token and highest masking-effect token differed. The result was also rendered in an interactive HTML explorer.

## 3. Main finding

The model predicted class 1 with probability **0.9999999**, but the explanation signals did not agree:

- Highest-attention token: **`near`**, with attention weight approximately **0.598**.
- Highest gradient-saliency token: **`near`**.
- Highest masking-effect token: **`cobalt`**, with probability delta approximately **1.000**.
- Stability warning: **triggered**.

The pilot therefore produces a concrete counterexample to the assumption that the most attended token is automatically the most output-relevant token.

## 4. Interpretation

The warning is useful as a review cue. It does not decide which explanation is correct, and it does not turn masking into a complete causal analysis. It tells the user that at least two inspection methods disagree and that the visualization should be treated cautiously.

This result also shows why confidence is not enough. The classifier was almost certain about its prediction while the attention leader and masking-effect leader diverged. A confident prediction can still have an ambiguous explanation.

## 5. Limitations

The pilot uses one synthetic example, one custom attention layer, one seed, and one masking intervention. Attention, gradients, and masking effects are not interchangeable measures of causality. No language-model benchmark, multiple-model comparison, or user comprehension study was conducted.

## 6. Reproduction

From the project directory:

```bash
python3 src/toy_attention.py
python3 src/make_explorer.py
python3 src/report.py
```

The recorded analysis is in [`experiments/attention-analysis.json`](../06-fault-tolerant-training-design/experiments/attention-analysis.json), and the interactive artifact is [`figures/attention-stability-explorer.html`](../06-fault-tolerant-training-design/figures/attention-stability-explorer.html).

## References

- [Attention is not Explanation](https://arxiv.org/abs/1902.10186)
- [Attention is not not Explanation](https://arxiv.org/abs/1908.04626)
