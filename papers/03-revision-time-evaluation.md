# Revision-Time Evaluation: Exposing Future Leakage in a Synthetic Temporal Benchmark

**Author:** Luke Anglin<br>
**Status:** Independent pilot paper; not peer-reviewed<br>
**Date:** July 2026

## Abstract

Static evaluation can hide whether a system answers according to the knowledge available at a historical cutoff. This pilot constructs a small revision-aware benchmark from three synthetic articles, each with a pre-update and post-update fact, and evaluates two retrieval policies: a temporal index that respects the requested cutoff and a future-leaking index that always uses the latest revision. The temporal index answers all six cases correctly, while the future-leaking index answers only half overall and fails all three pre-update cases. The result demonstrates, in a controlled fixture, that preserving revision timestamps changes the evaluation question from “does the system know the latest fact?” to “does the system know the fact available at the requested time?” It does not measure real model memorization or Wikipedia-scale retrieval quality.

## 1. Research question

Can a benchmark that preserves revision timestamps expose future-data leakage that a static snapshot hides?

This matters for historical evaluation, knowledge-cutoff analysis, and any system expected to answer questions using only information available at a specified time.

## 2. Method

The pilot used three synthetic articles—Northstar Protocol, Bluehaven Transit, and Orchid Codec. Each article had a fact that changed between two revisions. For each article, the benchmark generated one case before the update and one case after the update, producing six cases total.

The temporal index selected the latest revision at or before the case cutoff. The future-leaking index selected the latest revision overall, including revisions that occurred after the requested cutoff. Each answer was compared with the case’s cutoff-specific gold answer.

## 3. Main finding

The timestamp-aware index was correct on all six cases:

- Temporal index overall accuracy: **6/6, or 100%**.
- Future-leaking index overall accuracy: **3/6, or 50%**.
- Temporal index pre-update accuracy: **3/3, or 100%**.
- Future-leaking index pre-update accuracy: **0/3, or 0%**.
- Future-leakage errors: **3**.

The failure mode is clean: when asked about an earlier cutoff, the future-leaking index returns the later fact and therefore answers with information that was not yet available.

## 4. Interpretation

The pilot shows why a static corpus can be insufficient for temporal evaluation. A system can appear correct when judged against the latest snapshot while still failing a historical question. A revision-aware benchmark makes the information boundary explicit and produces a direct test for future-data leakage.

The contribution at this stage is a testable evaluation construction, not a claim about language-model behavior. The next credible experiment should use a small real Wikimedia sample with revision provenance, then evaluate retrieval and language-model systems under temporal splits.

## 5. Limitations

The fixture contains only three fictional articles and two revisions per article. The pilot does not measure model memorization, retrieval ranking, answer generation, contamination in pretraining data, or real-world knowledge drift. It also does not compare alternative temporal retrieval designs.

## 6. Reproduction

From the project directory:

```bash
python3 src/build_temporal.py
python3 src/evaluate.py
python3 src/report.py
```

The synthetic cases and results are in [`experiments/`](../03-llm-evaluation-judge-agreement/experiments/), and the revision fixture is in [`fixtures/revisions.json`](../03-llm-evaluation-judge-agreement/fixtures/revisions.json).

## References

- [Wikimedia dump formats](https://meta.wikimedia.org/wiki/Data_dumps/What%27s_available_for_download)
- [LatestEval](https://ojs.aaai.org/index.php/AAAI/article/view/29822)
- [Dynamic benchmark survey](https://arxiv.org/abs/2502.17521)
