# Independent AI Research Engineering

I build small, reproducible studies around the systems problems that make AI useful in practice: performance, evaluation, interpretability, and reproducibility.

These are independent research prototypes—not peer-reviewed publications and not claims of frontier-scale infrastructure. Each project separates measured results from proposed next steps and includes code, experiment outputs, citations, and limitations.

## Repository map

| If you want to... | Start here |
|---|---|
| See every paper and artifact location | [`papers/README.md`](papers/README.md) |
| Read the findings quickly | [`papers/`](papers/) |
| Download the paper PDFs | [`output/pdf/`](output/pdf/) |
| Edit or recompile the papers | [`papers/latex/`](papers/latex/) |
| Reproduce a pilot | Open its project README in [`Current studies`](#current-studies) |
| Inspect measured outputs | Open that project’s `experiments/` folder |
| Review the generated report | Open that project’s `report.md` |

## Pilot papers and main findings

The four completed pilots now have short, evidence-linked papers in [`papers/`](papers/). Each is available as a quick-reading Markdown paper and a compiled LaTeX PDF; the editable sources are linked from [`papers/README.md`](papers/README.md). The remaining six projects are research briefs and do not yet have measured findings.

| Study | Main finding | Evidence | Markdown | PDF |
|---|---|---|---|---|
| Attention Regime Predictor | SDPA was faster than the local manual implementation in all eight CPU rows, with a 1.96x median speedup; the selector chose the faster path on both held-out rows. | 8 benchmark rows; 2 held-out rows | [Read](papers/01-attention-regime-predictor.md) | [PDF](output/pdf/01-attention-regime-predictor.pdf) |
| Revision-Time Evaluation | The timestamp-aware index was correct on all six synthetic cases; the future-leaking index failed all three pre-update cases. | 3 articles; 6 cases | [Read](papers/03-revision-time-evaluation.md) | [PDF](output/pdf/03-revision-time-evaluation.pdf) |
| Counterfactual Attention Stability | The highest-attention token differed from the highest masking-effect token, triggering a warning despite a near-certain prediction. | 1 synthetic classifier example | [Read](papers/06-counterfactual-attention-stability.md) | [PDF](output/pdf/06-counterfactual-attention-stability.pdf) |
| Reproducibility Drift Detector | The detector identified prompt/configuration drift and isolated the changed citation canary while format and refusal remained stable. | 3 canaries; 0.92 threshold | [Read](papers/10-reproducibility-drift-detector.md) | [PDF](output/pdf/10-reproducibility-drift-detector.pdf) |

## Current studies

| Project | Research question | Pilot |
|---|---|---|
| [Attention Regime Predictor](01-attention-throughput-lab/) | Can workload features predict which exact attention implementation will be faster? | Local CPU benchmark and held-out selector |
| [Revision-Time Evaluation](03-llm-evaluation-judge-agreement/) | Can timestamped revisions expose future-data leakage hidden by static benchmarks? | Synthetic temporal benchmark |
| [Counterfactual Attention Stability](06-fault-tolerant-training-design/) | Can a tool warn when attention and output sensitivity disagree? | Synthetic attention model and explorer |
| [Reproducibility Drift Detector](10-quality-cost-router/) | Can manifests and canaries detect declared and behavioral experiment drift? | Deterministic local pilot |

## Reproduce

The projects use Python 3.11 with PyTorch, NumPy, scikit-learn, and pytest. Each project README contains its commands. The current pilots are intentionally small so the claims can be inspected before scaling them to real data, GPU hardware, or model providers.

## Research direction

The next phase is to replace the synthetic pilots with real Wikimedia revision data, broader GPU workload measurements, multiple small language models, and real provider/model version drift. Publication claims will only be made after deeper prior-art review and stronger experiments.

## License

Code is released under the MIT License. Source datasets and model outputs retain their original terms; see each project's citations and provenance notes.
