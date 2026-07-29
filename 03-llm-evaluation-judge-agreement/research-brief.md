# Research brief: LLM Evaluation Judge Agreement

## Why it matters

Evaluation is becoming a scientific object, not just a score attached to a model. Public benchmarks can be contaminated, automated judges can be biased, and different metrics can disagree. This topic is directly aligned with the NeurIPS 2026 Evaluations & Datasets track.

## Candidate question

When do automated LLM judges disagree with human ratings or deterministic task outcomes, and can a calibration policy predict when a judge is unreliable?

## Measurable contribution

Create a small, documented test set of realistic tasks; compare deterministic graders, one or more LLM judges, and human labels; report agreement, disagreement slices, calibration, cost, and inter-rater uncertainty. Keep prompts, judge versions, and evaluation settings versioned.

## Difficulty / value

Medium-high; highest direct fit to the current paper and strongest likely portfolio anchor. Avoid claiming universal judge reliability from a small dataset.

## Starting sources

- HELM: https://arxiv.org/abs/2211.09110
- LLM evaluation survey: https://arxiv.org/abs/2407.04069
- NeurIPS 2026 E&D call: https://neurips.cc/Conferences/2026/CallForEvaluationsDatasets

## Possible venue fit

NeurIPS Evaluations & Datasets, evaluation workshop, TMLR, or an applied ML venue.
