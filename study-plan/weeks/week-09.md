# Week 9 — 2-D DP & Greedy · LLM Inference Serving Platform

**DSA:** 2-D DP, greedy  
**System Design:** LLM inference serving (AI Engineer)  
**Spaced repetition:** 5 from Weeks 6–7

---

## Monday — 2-D DP Intro + Spaced Rep (≤2h)

| Time | Task |
|------|------|
| 50 min | **Spaced rep:** Subsets, Combination Sum, Word Search II, Number of Islands, Coin Change. |
| 30 min | **LC 62 Unique Paths** (Med, B75, NC). |
| 35 min | **LC 1143 Longest Common Subsequence** (Med, B75, NC, ★). |

---

## Tuesday — Classic 2-D DP (≤2h)

| Time | Task |
|------|------|
| 50 min | **LC 72 Edit Distance** (Med, B75, NC, ★). |
| 40 min | **LC 97 Interleaving String** (Med, NC). |
| 25 min | Space-optimize LCS to 1-D row. |

---

## Wednesday — Greedy (≤2h)

| Time | Task |
|------|------|
| 40 min | **LC 55 Jump Game** (Med, B75, NC, ★). |
| 40 min | **LC 45 Jump Game II** (Med, NC). |
| 35 min | **LC 763 Partition Labels** (Med, B75, NC). |

```python
def jump(nums):
    far = end = jumps = 0
    for i, n in enumerate(nums[:-1]):
        far = max(far, i + n)
        if i == end:
            jumps += 1
            end = far
    return jumps
```

---

## Thursday — More DP/Greedy (≤2h)

| Time | Task |
|------|------|
| 45 min | **LC 312 Burst Balloons** (Hard, NC) — interval DP outline. |
| 40 min | **LC 134 Gas Station** (Med, B75, NC). |
| 30 min | **LC 846 Hand of Straights** (Med, NC). |

---

## Friday — LLM Serving Concepts (≤2h)

| Time | Task |
|------|------|
| 90 min | Study: continuous batching, KV cache, TTFT vs TPOT, GPU memory math. |
| 20 min | Calculate VRAM for 7B model inference. |
| 10 min | Note autoscaling signals (queue depth, GPU util). |

**VRAM estimate (7B FP16):**
- Weights ≈ 14 GB
- KV cache per token per layer — batch dependent; 8k context × batch 32 can dominate

---

## Saturday — DP + Greedy Consolidation (4h)

| Time | Task |
|------|------|
| 60 min | Cold: LCS, Edit Distance, Jump Game II. |
| 45 min | **LC 10 Regular Expression Matching** (Hard, B75, NC) — study solution. |
| 45 min | **LC 135 Candy** (Hard, NC). |
| 45 min | Greedy vs DP decision checklist. |
| 25 min | Retro. |

---

## Sunday — System Design: LLM Inference Serving Platform (4h)

### Requirements

| Type | Detail |
|------|--------|
| Functional | OpenAI-compatible `/v1/chat/completions`, multi-model, streaming |
| Non-functional | 5k RPS peak (short prompts), p99 TTFT <800ms, 99.9% uptime |
| GPU | Mix 7B–70B models, cost-efficient |

### Capacity

- Avg prompt 500 tok, output 200 tok
- 7B on A100: ~3k tok/s aggregate with batching → ~4–5 concurrent heavy streams/GPU
- 5k RPS × 200 out tok = 1M tok/s peak → **~300–400 A100 equivalents** (rough; batching helps)
- Queue: 10k max depth; shed load at 429

### API

```
POST /v1/chat/completions
  { "model": "llama-70b", "messages": [...], "stream": true, "max_tokens": 256 }

GET  /v1/models
GET  /health/gpu  → per-node utilization
```

### Data Model

```
models_registry: model_id, weights_uri, gpu_memory_gb, max_batch
request_queue: priority, arrival_ts, payload_ref (S3 for large)
metrics_ts: gpu_id, kv_cache_mb, batch_size, ttft_ms, tpot_ms
```

### Mermaid

```mermaid
flowchart TB
    C[Clients] --> GW[API Gateway + Rate Limit]
    GW --> SCH[Scheduler / Router]
    SCH --> Q[(Request Queue)]
    Q --> W1[Worker GPU 1]
    Q --> W2[Worker GPU 2]
    W1 --> KV[KV Cache Manager]
    W2 --> KV
    W1 --> M1[Model Shard 7B]
    SCH --> AUTOS[Autoscaler]
    AUTOS --> K8S[K8s GPU Node Pool]
```

### Deep Dives

1. **Continuous batching** — dynamic add/remove sequences per forward pass (vLLM).
2. **KV cache** — PagedAttention; prefix caching for repeated system prompts.
3. **Autoscaling** — scale on queue wait p95; scale-down cooldown 10 min (GPU boot cost).

### Failure Modes

| Failure | Mitigation |
|---------|------------|
| OOM on long context | Cap max_tokens; preempt low-priority |
| GPU straggler | Health check; drain node |
| Model load slow | Pre-warm replicas; keep 1 hot standby |
| Thundering herd | Token bucket at gateway |

### 35-Min Mock Script

| Min | Focus | Probe |
|-----|-------|-------|
| 0–5 | OpenAI-compatible API, streaming | "70B vs 7B routing?" |
| 5–12 | Request path: gateway → queue → GPU worker | "5k RPS realistic?" |
| 12–20 | Continuous batching + KV cache memory math | "32k context user?" |
| 20–28 | Autoscaling on queue depth; K8s GPU nodes | "Cold start?" |
| 28–35 | Multi-model: model router by SLA/cost | "LoRA adapters?" |

---

## Week 9 Checklist

- [ ] 2-D DP + greedy problems 91–100
- [ ] ★ LCS, Edit Distance, Jump Game
- [ ] LLM serving mock complete
