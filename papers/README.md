# Pilot Papers and Main Findings

These short papers document the four measured pilots in this portfolio. They are independent research artifacts, not peer-reviewed publications, and their claims are intentionally limited to the recorded experiments.

Each study is available as Markdown for quick reading and as a compiled PDF. The editable LaTeX sources live in [`latex/`](latex/). The table below is the complete location map for the current evidence.

## Findings at a glance

| Study | Main finding | Evidence | Markdown | PDF |
|---|---|---|---|---|
| Attention Regime Predictor | PyTorch SDPA was faster than the local manual implementation across all eight tested CPU configurations, with a 1.96x median speedup; a small selector chose the faster implementation on both held-out rows. | 8 benchmark configurations; 2 held-out selector rows | [Read](01-attention-regime-predictor.md) | [PDF](../output/pdf/01-attention-regime-predictor.pdf) |
| Revision-Time Evaluation | A timestamp-aware index answered all six synthetic cutoff cases correctly, while an index using the latest revision failed all three pre-update cases. | 3 synthetic articles; 6 temporal cases | [Read](03-revision-time-evaluation.md) | [PDF](../output/pdf/03-revision-time-evaluation.pdf) |
| Counterfactual Attention Stability | The highest-attention token and the token with the largest masking effect diverged, triggering a warning despite a near-certain model prediction. | 1 synthetic classifier example; interactive explorer | [Read](06-counterfactual-attention-stability.md) | [PDF](../output/pdf/06-counterfactual-attention-stability.pdf) |
| Reproducibility Drift Detector | A manifest plus canaries separated declared configuration drift from behavioral drift and isolated a changed citation output while two canaries remained stable. | 3 deterministic canaries; threshold 0.92 | [Read](10-reproducibility-drift-detector.md) | [PDF](../output/pdf/10-reproducibility-drift-detector.pdf) |

## Complete artifact map

| Study | Project README | Brief / citations | Code / tests | Report | Experiment outputs | Visualization | LaTeX source |
|---|---|---|---|---|---|---|---|
| Attention Regime Predictor | [`README.md`](../01-attention-throughput-lab/README.md) | [`research-brief.md`](../01-attention-throughput-lab/research-brief.md) · [`CITATIONS.md`](../01-attention-throughput-lab/CITATIONS.md) | [`src/`](../01-attention-throughput-lab/src/) | [`report.md`](../01-attention-throughput-lab/report.md) | [`experiments/`](../01-attention-throughput-lab/experiments/) | — | [`01-attention-regime-predictor.tex`](latex/01-attention-regime-predictor.tex) |
| Revision-Time Evaluation | [`README.md`](../03-llm-evaluation-judge-agreement/README.md) | [`research-brief.md`](../03-llm-evaluation-judge-agreement/research-brief.md) · [`CITATIONS.md`](../03-llm-evaluation-judge-agreement/CITATIONS.md) | [`src/`](../03-llm-evaluation-judge-agreement/src/) | [`report.md`](../03-llm-evaluation-judge-agreement/report.md) | [`experiments/`](../03-llm-evaluation-judge-agreement/experiments/) and [`fixtures/`](../03-llm-evaluation-judge-agreement/fixtures/) | — | [`03-revision-time-evaluation.tex`](latex/03-revision-time-evaluation.tex) |
| Counterfactual Attention Stability | [`README.md`](../06-fault-tolerant-training-design/README.md) | [`research-brief.md`](../06-fault-tolerant-training-design/research-brief.md) · [`CITATIONS.md`](../06-fault-tolerant-training-design/CITATIONS.md) | [`src/`](../06-fault-tolerant-training-design/src/) | [`report.md`](../06-fault-tolerant-training-design/report.md) | [`experiments/`](../06-fault-tolerant-training-design/experiments/) | [`interactive explorer`](../06-fault-tolerant-training-design/figures/attention-stability-explorer.html) | [`06-counterfactual-attention-stability.tex`](latex/06-counterfactual-attention-stability.tex) |
| Reproducibility Drift Detector | [`README.md`](../10-quality-cost-router/README.md) | [`research-brief.md`](../10-quality-cost-router/research-brief.md) · [`CITATIONS.md`](../10-quality-cost-router/CITATIONS.md) | [`src/`](../10-quality-cost-router/src/) and [`tests/`](../10-quality-cost-router/tests/) | [`report.md`](../10-quality-cost-router/report.md) | [`experiments/`](../10-quality-cost-router/experiments/) | — | [`10-reproducibility-drift-detector.tex`](latex/10-reproducibility-drift-detector.tex) |

## How to read these papers

The findings show that each prototype produces an inspectable result. They do not establish broad performance, universal thresholds, or novelty. The next research phase is to scale the strongest pilots to real data, additional models or hardware, and stronger baselines.
