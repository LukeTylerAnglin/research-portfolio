# Pilot report: Reproducibility Drift Detector

## Claim status

This local pilot uses deterministic canary strings. It validates that configuration and behavioral changes produce an auditable drift report; it does not establish provider-wide drift detection performance.

## Hypothesis

A manifest plus canary outputs can distinguish declared configuration drift from observed behavioral drift.

## Pilot result

- Configuration changed: True
- Canary hash changed: True
- Behavioral drift detected: True
- Drifted canaries: citation

## Interpretation

The pilot catches a prompt-version change and identifies the citation canary as behaviorally changed while leaving stable canaries below the threshold. A serious study should introduce real model/provider runs and measure detection delay, false alarms, and conclusion reversals.

## Reproduction

```bash
python3 src/pilot.py
```

## Limitations

String similarity is not semantic equivalence. The pilot does not detect hidden provider changes that happen to preserve the canary outputs, and it does not define a universal drift threshold.
