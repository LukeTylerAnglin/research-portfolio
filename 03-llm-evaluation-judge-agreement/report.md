# Pilot report: Revision-Time Evaluation

## Claim status

This pilot uses a deliberately small synthetic revision fixture. It validates the temporal benchmark construction and leakage analysis; it is not a Wikipedia-scale or language-model evaluation.

## Hypothesis

A benchmark that preserves revision timestamps can expose future-data leakage that a static snapshot hides.

## Pilot result

- Cases: 6
- Temporal index accuracy: 100%
- Future-leaking index accuracy overall: 50%
- Future-leaking index accuracy before the update: 0%
- Pre-update leakage errors: 3

## Interpretation

The synthetic fixture behaves as designed: a future-aware index answers with later revisions even when the requested cutoff predates the update. The next research step is to replace the fixture with a licensed, timestamped Wikipedia sample and test retrieval or language-model systems under temporal splits.

## Reproduction

```bash
python3 src/build_temporal.py
python3 src/evaluate.py
```

## Limitations

The fixture contains three fictional articles and two revisions per article. The pilot does not measure model memorization, retrieval quality, or real-world knowledge drift.
