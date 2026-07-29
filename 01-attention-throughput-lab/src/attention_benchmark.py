"""Measure two exact attention implementations on the local machine."""
from __future__ import annotations

import json
import platform
import statistics
import time
from pathlib import Path

import torch


def manual_attention(q: torch.Tensor, k: torch.Tensor, v: torch.Tensor) -> torch.Tensor:
    scale = q.shape[-1] ** -0.5
    scores = torch.matmul(q, k.transpose(-2, -1)) * scale
    return torch.matmul(torch.softmax(scores, dim=-1), v)


def timed(fn, q, k, v, warmup=2, trials=5):
    for _ in range(warmup):
        fn(q, k, v)
    samples = []
    for _ in range(trials):
        start = time.perf_counter()
        out = fn(q, k, v)
        if q.device.type == "cuda":
            torch.cuda.synchronize()
        samples.append((time.perf_counter() - start) * 1000)
    return out, statistics.median(samples), samples


def run(output: str | Path, device: str = "cpu"):
    torch.set_num_threads(max(1, min(4, torch.get_num_threads())))
    dev = torch.device(device)
    configs = []
    for batch in (1, 2):
        for seq in (32, 64, 128, 256):
            configs.append((batch, 4, seq, 32))
    records = []
    for batch, heads, seq, dim in configs:
        torch.manual_seed(7 + seq + batch)
        q = torch.randn(batch, heads, seq, dim, device=dev)
        k = torch.randn_like(q)
        v = torch.randn_like(q)
        manual_out, manual_ms, manual_samples = timed(manual_attention, q, k, v)
        sdpa_out, sdpa_ms, sdpa_samples = timed(
            lambda a, b, c: torch.nn.functional.scaled_dot_product_attention(a, b, c), q, k, v
        )
        max_error = float((manual_out - sdpa_out).abs().max().item())
        records.append({
            "batch": batch,
            "heads": heads,
            "seq": seq,
            "head_dim": dim,
            "manual_ms": manual_ms,
            "sdpa_ms": sdpa_ms,
            "manual_samples_ms": manual_samples,
            "sdpa_samples_ms": sdpa_samples,
            "sdpa_speedup": manual_ms / sdpa_ms if sdpa_ms else None,
            "max_abs_error": max_error,
        })
    payload = {
        "environment": {"python": platform.python_version(), "torch": torch.__version__, "device": str(dev), "threads": torch.get_num_threads()},
        "records": records,
    }
    Path(output).parent.mkdir(parents=True, exist_ok=True)
    Path(output).write_text(json.dumps(payload, indent=2))
    return payload


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", default="experiments/attention-pilot.json")
    parser.add_argument("--device", default="cpu")
    args = parser.parse_args()
    run(args.output, args.device)
