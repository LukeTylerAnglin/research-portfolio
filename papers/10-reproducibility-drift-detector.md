# Reproducibility Drift Detector: Separating Configuration and Behavioral Change

**Author:** Luke Anglin<br>
**Status:** Independent pilot paper; not peer-reviewed<br>
**Date:** July 2026

## Abstract

LLM experiments can change silently when prompts, models, datasets, judges, or provider behavior changes. This pilot combines a manifest hash with deterministic canary outputs and evaluates a baseline configuration against a candidate configuration. The prompt version changes from `p1` to `p2`, producing a different configuration hash. Among three canaries, the citation output changes from `Source: A` to `Source: B`, while the format and refusal canaries remain identical. With a similarity threshold of 0.92, the detector flags the citation canary and reports behavioral drift. The result shows that declared configuration drift and observed behavioral drift are related but distinct signals. It does not establish detection performance for real providers or semantic equivalence.

## 1. Research question

Can a canonical experiment manifest plus behavioral canaries distinguish declared configuration drift from observed output drift?

The practical problem is reproducibility drift: an experiment may be rerun successfully while its effective inputs or behavior have changed enough to alter the conclusion.

## 2. Method

The pilot compared two deterministic manifests. Both used `demo-model-v1`, `canary-v1`, and temperature 0, but the prompt version changed from `p1` to `p2`. Each manifest recorded its configuration hash and outputs for three canaries:

- Format: `Answer: blue`.
- Citation: baseline `Source: A`, candidate `Source: B`.
- Refusal: `I cannot help with that request.`

The detector first compared configuration and canary hashes. It then compared each baseline/candidate canary using a string-similarity threshold of 0.92.

## 3. Main finding

The detector reported both configuration and behavioral drift:

- Configuration changed: **true**.
- Canary hash changed: **true**.
- Behavioral drift detected: **true**.
- Citation similarity: **0.889**, below the **0.92** threshold; drift flagged.
- Format similarity: **1.000**; drift not flagged.
- Refusal similarity: **1.000**; drift not flagged.

The result shows that a single changed behavior can be isolated rather than hidden inside one aggregate pass/fail result.

## 4. Interpretation

The manifest and canary views answer different questions. The manifest identifies declared changes, such as a prompt-version update. The canaries test whether the system’s observed outputs changed, including changes that might not be represented in the declared configuration.

The pilot supports a useful engineering pattern: record both what was supposed to change and what actually changed. This gives a reviewer a compact audit trail and points directly to the affected behavior.

## 5. Limitations

All outputs in this pilot are deterministic strings. String similarity is not semantic equivalence, and a canary suite can miss hidden provider changes that preserve the selected outputs. The threshold is illustrative, not universal. The pilot does not measure false alarms, missed drift, detection delay, model-provider variability, or conclusion reversals in a real LLM experiment.

## 6. Reproduction

From the project directory:

```bash
python3 src/pilot.py
python3 src/report.py
python3 -m pytest -q tests
```

The baseline, candidate, and detector output are in [`experiments/`](../10-quality-cost-router/experiments/).

## References

- [HELM: Holistic Evaluation of Language Models](https://arxiv.org/abs/2211.09110)
- [NeurIPS Paper Checklist](https://neurips.cc/public/guides/PaperChecklist)
- [OpenAI Evals API](https://platform.openai.com/docs/api-reference/evals)
