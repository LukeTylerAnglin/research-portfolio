# Pilot report: Counterfactual Attention Stability

## Claim status

This pilot uses a tiny attention classifier trained on synthetic token patterns. It validates the analysis and visualization mechanism, not a claim about a frontier model.

## Hypothesis

Attention should be accompanied by a stability warning when the highest-attention token has a much smaller counterfactual output effect than another token.

## Pilot result

- Tokens: amber, beacon, near, cobalt, river
- Predicted class probability: 1.000
- Highest-attention token: near
- Highest counterfactual-effect token: cobalt
- Warning triggered: True

## Interpretation

The pilot produces a concrete inspectability artifact and a warning rule. The next study should test many seeds, examples, and architectures and compare the warning against human interpretation errors.

## Reproduction

```bash
python3 src/toy_attention.py
python3 src/make_explorer.py
```

## Limitations

This is a synthetic task with one custom attention layer and a small masking intervention. Attention, gradients, and masking are not interchangeable causal explanations.
