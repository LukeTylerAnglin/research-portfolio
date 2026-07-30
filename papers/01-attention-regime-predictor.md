# Attention Regime Predictor: A Small CPU Pilot of Workload-Aware Selection

**Author:** Luke Anglin<br>
**Status:** Independent pilot paper; not peer-reviewed<br>
**Date:** July 2026

## Abstract

Attention performance is often summarized with a single benchmark number even though latency can vary with batch size, sequence length, head count, hardware, and implementation. This pilot measures a manually written exact-attention implementation against PyTorch scaled dot-product attention (SDPA) on eight CPU workload configurations, then tests a small selector on two held-out configurations. In the latest recorded run, SDPA is faster in all eight measured rows, with a median speedup of 1.96x and a maximum observed speedup of 2.73x. The outputs remain numerically close, with a largest observed absolute difference of 5.36 × 10⁻⁷. The selector chooses SDPA on both held-out rows. These results validate the measurement and selection workflow, but the small CPU-only experiment does not establish a general hardware-aware policy or a publishable systems result.

## 1. Research question

Can a workload-aware selector choose the faster of two exact attention implementations for an unseen workload shape?

The practical motivation is straightforward: an implementation that is faster for one shape may not be the fastest for another. A benchmark that reports only one configuration can hide that behavior.

## 2. Method

The experiment compared a manual attention path with PyTorch SDPA using Python 3.11, PyTorch 2.11.0, four CPU threads, and the local CPU device. The benchmark varied batch size across 1 and 2 and sequence length across 32, 64, 128, and 256. Each row recorded five timing samples for each implementation and compared the resulting outputs.

The selector used six benchmark rows for training and held out two rows for evaluation. It predicted the latency of each implementation from the workload configuration and selected the predicted faster path.

## 3. Main finding

SDPA was faster in every measured configuration:

- Median speedup over manual attention: **1.96x**.
- Largest speedup: **2.73x** at batch 1 and sequence length 32.
- Largest observed absolute output difference: **5.36 × 10⁻⁷**.
- Held-out selector accuracy: **2/2 rows, or 100%**.

The result supports a narrow conclusion: even this small local benchmark can expose a consistent implementation difference and provide enough signal for a simple held-out selector in the tested workload range.

## 4. Interpretation

The pilot is more useful as a measurement protocol than as a claim that SDPA is universally faster. It demonstrates the right shape of evidence for a systems study: controlled inputs, repeated timing, numerical equivalence checks, a held-out selection test, and an explicit hardware record.

The selector result is encouraging but weakly supported because the test set contains only two rows and the benchmark covers one CPU environment. The exact speedup is also sensitive to local timing noise, as shown by rerunning the same pilot. A stronger result would require more shapes, more machines, GPU measurements, repeated trials across controlled machine states, and a selector tested on workload regimes not represented in training.

## 5. Limitations

This is a local CPU pilot with two implementations, eight configurations, and two held-out selector rows. Timing is sensitive to thread scheduling and machine load. No GPU kernel counters, memory measurements, or cross-hardware results were collected. The experiment does not establish novelty, production throughput, or a universal dispatch policy.

## 6. Reproduction

From the project directory:

```bash
python3 src/attention_benchmark.py --output experiments/attention-pilot.json
python3 src/predictor.py --input experiments/attention-pilot.json --output experiments/predictor-pilot.json
python3 src/report.py
```

The recorded inputs and outputs are in [`experiments/`](../01-attention-throughput-lab/experiments/), with the project code and tests in [`01-attention-throughput-lab/`](../01-attention-throughput-lab/).

## References

- [FlashAttention](https://arxiv.org/abs/2205.14135)
- [FlashAttention-2](https://arxiv.org/abs/2307.08691)
- [Attention-kernel autotuning study](https://riunet.upv.es/server/api/core/bitstreams/b526e9a5-a773-4e2f-8a2a-6febd6effdb6/content)
