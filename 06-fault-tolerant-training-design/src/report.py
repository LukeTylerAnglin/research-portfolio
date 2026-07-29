from __future__ import annotations
import json
from pathlib import Path


def write_report(input_path, output_path):
    d = json.loads(Path(input_path).read_text())
    text = f"""# Pilot report: Counterfactual Attention Stability

## Claim status

This pilot uses a tiny attention classifier trained on synthetic token patterns. It validates the analysis and visualization mechanism, not a claim about a frontier model.

## Hypothesis

Attention should be accompanied by a stability warning when the highest-attention token has a much smaller counterfactual output effect than another token.

## Pilot result

- Tokens: {', '.join(d['tokens'])}
- Predicted class probability: {d['class_probability']:.3f}
- Highest-attention token: {d['attention_top_token']}
- Highest counterfactual-effect token: {d['counterfactual_top_token']}
- Warning triggered: {d['stability_warning']}

## Interpretation

The pilot produces a concrete inspectability artifact and a warning rule. The next study should test many seeds, examples, and architectures and compare the warning against human interpretation errors.

## Reproduction

```bash
python3 src/toy_attention.py
python3 src/make_explorer.py
```

## Limitations

This is a synthetic task with one custom attention layer and a small masking intervention. Attention, gradients, and masking are not interchangeable causal explanations.
"""
    Path(output_path).write_text(text)


if __name__ == "__main__":
    write_report("experiments/attention-analysis.json", "report.md")
