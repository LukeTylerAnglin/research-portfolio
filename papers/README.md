# Pilot Papers and Main Findings

These short papers document the four measured pilots in this portfolio. They are independent research artifacts, not peer-reviewed publications, and their claims are intentionally limited to the recorded experiments.

## Findings at a glance

| Study | Main finding | Evidence |
|---|---|---|
| [Attention Regime Predictor](01-attention-regime-predictor.md) | PyTorch SDPA was faster than the local manual implementation across all eight tested CPU configurations, with a 1.96x median speedup; a small selector chose the faster implementation on both held-out rows. | 8 benchmark configurations; 2 held-out selector rows |
| [Revision-Time Evaluation](03-revision-time-evaluation.md) | A timestamp-aware index answered all six synthetic cutoff cases correctly, while an index using the latest revision failed all three pre-update cases. | 3 synthetic articles; 6 temporal cases |
| [Counterfactual Attention Stability](06-counterfactual-attention-stability.md) | The highest-attention token and the token with the largest masking effect diverged, triggering a warning despite a near-certain model prediction. | 1 synthetic classifier example; interactive explorer |
| [Reproducibility Drift Detector](10-reproducibility-drift-detector.md) | A manifest plus canaries separated declared configuration drift from behavioral drift and isolated a changed citation output while two canaries remained stable. | 3 deterministic canaries; threshold 0.92 |

## How to read these papers

The findings show that each prototype produces an inspectable result. They do not establish broad performance, universal thresholds, or novelty. The next research phase is to scale the strongest pilots to real data, additional models or hardware, and stronger baselines.
