# Research brief: Attention Throughput Lab

## Why it matters

Attention remains a major systems bottleneck as context length and serving demand grow. FlashAttention showed that reducing GPU memory traffic can improve exact attention without approximating the math; later work further optimized parallelism and newer hardware. This is a high-value research-engineering topic because it combines algorithmic reasoning, GPU measurement, and systems discipline.

## Candidate question

Under what sequence lengths, head dimensions, batch sizes, and hardware conditions does an IO-aware attention implementation beat a standard implementation, and where do the gains disappear?

## Measurable contribution

Build a reproducible benchmark that reports latency, effective bandwidth, peak memory, numerical error, and variance across repeated trials for CPU and available GPU paths. The contribution is a careful boundary map, not a claim to invent a new kernel.

## Difficulty / value

High difficulty; very high signal for research engineering. Requires access to a usable GPU for the strongest version. A CPU or small-GPU version is still useful if clearly scoped.

## Starting sources

- FlashAttention: https://arxiv.org/abs/2205.14135
- FlashAttention-2: https://arxiv.org/abs/2307.08691
- FlashAttention-3: https://arxiv.org/abs/2407.08608

## Possible venue fit

Systems, ML systems, or efficiency workshop; a full conference paper would need a genuinely new measurement, method, or generalizable finding.
