"""Fit a small selector that predicts the faster exact implementation."""
from __future__ import annotations

import json
from pathlib import Path

import numpy as np
from sklearn.ensemble import RandomForestRegressor


FEATURES = ["batch", "heads", "seq", "head_dim"]


def run(input_path: str | Path, output_path: str | Path):
    payload = json.loads(Path(input_path).read_text())
    rows = payload["records"]
    if len(rows) < 4:
        raise ValueError("Need at least four benchmark rows")
    train = rows[:-2]
    test = rows[-2:]
    X = np.array([[r[k] for k in FEATURES] for r in train], dtype=float)
    models = {}
    for backend in ("manual", "sdpa"):
        model = RandomForestRegressor(n_estimators=64, random_state=4, min_samples_leaf=1)
        model.fit(X, np.array([r[f"{backend}_ms"] for r in train]))
        models[backend] = model
    predictions = []
    for row in test:
        features = np.array([[row[k] for k in FEATURES]], dtype=float)
        predicted = {name: float(model.predict(features)[0]) for name, model in models.items()}
        chosen = min(predicted, key=predicted.get)
        actual = min(("manual", row["manual_ms"]), ("sdpa", row["sdpa_ms"]), key=lambda x: x[1])[0]
        predictions.append({"config": {k: row[k] for k in FEATURES}, "predicted_ms": predicted, "chosen": chosen, "actual_fastest": actual, "correct": chosen == actual})
    result = {"train_rows": len(train), "test_rows": len(test), "predictions": predictions, "accuracy": sum(p["correct"] for p in predictions) / len(predictions)}
    Path(output_path).parent.mkdir(parents=True, exist_ok=True)
    Path(output_path).write_text(json.dumps(result, indent=2))
    return result


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", default="experiments/attention-pilot.json")
    parser.add_argument("--output", default="experiments/predictor-pilot.json")
    args = parser.parse_args()
    print(json.dumps(run(args.input, args.output), indent=2))
