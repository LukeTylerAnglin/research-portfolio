# Pilot Papers and Main Findings

These short papers document the four measured pilots in this portfolio. They are independent research artifacts, not peer-reviewed publications, and their claims are intentionally limited to the recorded experiments.

Each study is available as Markdown for quick reading and as a compiled PDF. The editable LaTeX sources live in [`latex/`](latex/).

## Findings at a glance

| Study | Main finding | Evidence | Markdown | PDF |
|---|---|---|---|---|
| Attention Regime Predictor | PyTorch SDPA was faster than the local manual implementation across all eight tested CPU configurations, with a 1.96x median speedup; a small selector chose the faster implementation on both held-out rows. | 8 benchmark configurations; 2 held-out selector rows | [Read](01-attention-regime-predictor.md) | [PDF](../output/pdf/01-attention-regime-predictor.pdf) |
| Revision-Time Evaluation | A timestamp-aware index answered all six synthetic cutoff cases correctly, while an index using the latest revision failed all three pre-update cases. | 3 synthetic articles; 6 temporal cases | [Read](03-revision-time-evaluation.md) | [PDF](../output/pdf/03-revision-time-evaluation.pdf) |
| Counterfactual Attention Stability | The highest-attention token and the token with the largest masking effect diverged, triggering a warning despite a near-certain model prediction. | 1 synthetic classifier example; interactive explorer | [Read](06-counterfactual-attention-stability.md) | [PDF](../output/pdf/06-counterfactual-attention-stability.pdf) |
| Reproducibility Drift Detector | A manifest plus canaries separated declared configuration drift from behavioral drift and isolated a changed citation output while two canaries remained stable. | 3 deterministic canaries; threshold 0.92 | [Read](10-reproducibility-drift-detector.md) | [PDF](../output/pdf/10-reproducibility-drift-detector.pdf) |

## How to read these papers

The findings show that each prototype produces an inspectable result. They do not establish broad performance, universal thresholds, or novelty. The next research phase is to scale the strongest pilots to real data, additional models or hardware, and stronger baselines.
