from __future__ import annotations

import json
import math
import random
from pathlib import Path

import torch
from torch import nn


VOCAB = ["amber", "cobalt", "beacon", "river", "quiet", "signal", "near", "far", "the", "a"]
TOKENS = {w: i for i, w in enumerate(VOCAB)}


class ToyAttentionClassifier(nn.Module):
    def __init__(self, dim=24):
        super().__init__()
        self.embedding = nn.Embedding(len(VOCAB), dim)
        self.q = nn.Linear(dim, dim, bias=False)
        self.k = nn.Linear(dim, dim, bias=False)
        self.v = nn.Linear(dim, dim, bias=False)
        self.out = nn.Linear(dim, 2)

    def forward(self, ids, attention_override=None):
        x = self.embedding(ids)
        q, k, v = self.q(x), self.k(x), self.v(x)
        scores = torch.matmul(q, k.transpose(-2, -1)) / math.sqrt(x.shape[-1])
        attention = torch.softmax(scores, dim=-1)
        if attention_override is not None:
            attention = attention_override
        attended = torch.matmul(attention, v)
        pooled = attended.mean(dim=1)
        return self.out(pooled), attention, x


def encode(words):
    return torch.tensor([[TOKENS[w] for w in words]], dtype=torch.long)


def train_model(seed=4):
    torch.manual_seed(seed)
    random.seed(seed)
    model = ToyAttentionClassifier()
    opt = torch.optim.Adam(model.parameters(), lr=0.03)
    data = []
    for _ in range(120):
        words = random.sample(VOCAB, 5)
        label = int("cobalt" in words)
        data.append((encode(words), label))
    for _ in range(120):
        for ids, label in data:
            logits, _, _ = model(ids)
            loss = nn.functional.cross_entropy(logits, torch.tensor([label]))
            opt.zero_grad(); loss.backward(); opt.step()
    return model


def analyze(words, output_path):
    model = train_model()
    ids = encode(words)
    model.zero_grad()
    logits, attention, embeddings = model(ids)
    embeddings.retain_grad()
    target = int(torch.softmax(logits.detach(), dim=-1).argmax())
    logits[0, target].backward()
    saliency = embeddings.grad.detach().norm(dim=-1)[0]
    attn = attention[0].mean(dim=0).detach()
    base_prob = float(torch.softmax(logits.detach(), dim=-1)[0, target])
    deltas = []
    for i in range(len(words)):
        masked = ids.clone()
        masked[0, i] = TOKENS["the"]
        with torch.no_grad():
            masked_prob = float(torch.softmax(model(masked)[0], dim=-1)[0, target])
        deltas.append(abs(base_prob - masked_prob))
    attn_order = sorted(range(len(words)), key=lambda i: float(attn[i]), reverse=True)
    delta_order = sorted(range(len(words)), key=lambda i: deltas[i], reverse=True)
    warning = attn_order[0] != delta_order[0] and deltas[attn_order[0]] < max(deltas) * 0.5
    result = {
        "tokens": words, "predicted_class": target, "class_probability": base_prob,
        "attention": [float(x) for x in attn], "gradient_saliency": [float(x) for x in saliency],
        "mask_probability_delta": deltas, "attention_top_token": words[attn_order[0]],
        "counterfactual_top_token": words[delta_order[0]], "stability_warning": warning,
        "synthetic_task": True,
    }
    Path(output_path).parent.mkdir(parents=True, exist_ok=True)
    Path(output_path).write_text(json.dumps(result, indent=2))
    return result


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", default="experiments/attention-analysis.json")
    args = parser.parse_args()
    print(json.dumps(analyze(["amber", "beacon", "near", "cobalt", "river"], args.output), indent=2))
