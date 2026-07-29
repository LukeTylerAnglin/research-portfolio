from __future__ import annotations
import json
from pathlib import Path


def write_report(input_path, output_path):
    d = json.loads(Path(input_path).read_text())
    drifted = [r["canary"] for r in d["canaries"] if r["drift"]]
    text = f"""# Pilot report: Reproducibility Drift Detector

## Claim status

This local pilot uses deterministic canary strings. It validates that configuration and behavioral changes produce an auditable drift report; it does not establish provider-wide drift detection performance.

## Hypothesis

A manifest plus canary outputs can distinguish declared configuration drift from observed behavioral drift.

## Pilot result

- Configuration changed: {d['config_changed']}
- Canary hash changed: {d['canary_hash_changed']}
- Behavioral drift detected: {d['behavioral_drift']}
- Drifted canaries: {', '.join(drifted) if drifted else 'none'}

## Interpretation

The pilot catches a prompt-version change and identifies the citation canary as behaviorally changed while leaving stable canaries below the threshold. A serious study should introduce real model/provider runs and measure detection delay, false alarms, and conclusion reversals.

## Reproduction

```bash
python3 src/pilot.py
```

## Limitations

String similarity is not semantic equivalence. The pilot does not detect hidden provider changes that happen to preserve the canary outputs, and it does not define a universal drift threshold.
"""
    Path(output_path).write_text(text)


if __name__ == "__main__":
    write_report("experiments/drift-results.json", "report.md")
