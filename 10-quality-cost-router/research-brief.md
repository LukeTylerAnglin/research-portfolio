# Research brief: Quality-Cost Model Router

## Why it matters

LLM deployments face a quality-cost-latency trade-off. Routing easy requests to smaller models and difficult requests to stronger models can reduce cost, but only if the router does not systematically send risky or ambiguous work to the wrong model.

## Candidate question

Can a transparent router preserve task quality while lowering cost, and how does its behavior change when model prices, capabilities, or task distributions shift?

## Measurable contribution

Compare fixed-model, random, complexity-heuristic, and learned-router baselines. Report quality-cost frontiers, routing accuracy, calibration, latency, and failure slices. Evaluate distribution shift rather than only an in-distribution test set.

## Difficulty / value

Medium-high; strong applied research and product-infrastructure signal. The novelty must come from the evaluation question, router design, or robustness result.

## Starting sources

- RouteLLM: https://arxiv.org/abs/2406.18665
- RouteLLM open-source framework: https://github.com/lm-sys/RouteLLM
- NeurIPS 2026 E&D call: https://neurips.cc/Conferences/2026/CallForEvaluationsDatasets

## Possible venue fit

LLM systems, efficient inference, evaluation, or applied ML workshop.
