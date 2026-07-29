# Independent AI Research Engineering

I build small, reproducible studies around the systems problems that make AI useful in practice: performance, evaluation, interpretability, and reproducibility.

These are independent research prototypes—not peer-reviewed publications and not claims of frontier-scale infrastructure. Each project separates measured results from proposed next steps and includes code, experiment outputs, citations, and limitations.

## Current studies

| Project | Research question | Pilot |
|---|---|---|
| [Attention Regime Predictor](01-attention-throughput-lab/) | Can workload features predict which exact attention implementation will be faster? | Local CPU benchmark and held-out selector |
| [Revision-Time Evaluation](03-llm-evaluation-judge-agreement/) | Can timestamped revisions expose future-data leakage hidden by static benchmarks? | Synthetic temporal benchmark |
| [Counterfactual Attention Stability](06-fault-tolerant-training-design/) | Can a tool warn when attention and output sensitivity disagree? | Synthetic attention model and explorer |
| [Reproducibility Drift Detector](10-quality-cost-router/) | Can manifests and canaries detect declared and behavioral experiment drift? | Deterministic local pilot |

## What is measured so far

- Attention: 1.97x median local CPU SDPA speedup in the latest pilot; 100% selector accuracy on two held-out configurations.
- Temporal evaluation: temporal index 100% accurate; future-leaking index 0% accurate on three pre-update synthetic cases.
- Attention stability: warning triggered when top attention and top masking-effect tokens diverged.
- Drift detection: configuration and behavioral drift both detected in the local canary pilot.

## Reproduce

The projects use Python 3.11 with PyTorch, NumPy, scikit-learn, and pytest. Each project README contains its commands. The current pilots are intentionally small so the claims can be inspected before scaling them to real data, GPU hardware, or model providers.

## Research direction

The next phase is to replace the synthetic pilots with real Wikimedia revision data, broader GPU workload measurements, multiple small language models, and real provider/model version drift. Publication claims will only be made after deeper prior-art review and stronger experiments.

## License

Code is released under the MIT License. Source datasets and model outputs retain their original terms; see each project's citations and provenance notes.
