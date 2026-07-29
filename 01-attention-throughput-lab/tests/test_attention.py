import torch
from src.attention_benchmark import manual_attention


def test_manual_attention_shape_and_finite_values():
    q = torch.randn(1, 2, 8, 4)
    out = manual_attention(q, q, q)
    assert out.shape == q.shape
    assert torch.isfinite(out).all()
