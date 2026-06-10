# Week 11 — Bit Manipulation, Prefix Sums + Mocks · Recommendation System E2E

**DSA:** Bits, prefix sums, **2× timed mocks**  
**System Design:** Recommendation system end-to-end (AI Engineer)  
**Spaced repetition:** 5 from Weeks 8–9

---

## Monday — Bit Manipulation + Spaced Rep (≤2h)

| Time | Task |
|------|------|
| 40 min | **Spaced rep:** LCS, Edit Distance, Jump Game, House Robber, Word Break. |
| 35 min | **LC 136 Single Number** (Easy, B75, NC, ★). XOR. |
| 40 min | **LC 191 Number of 1 Bits** (Easy, B75, NC). |

---

## Tuesday — More Bits (≤2h)

| Time | Task |
|------|------|
| 35 min | **LC 338 Counting Bits** (Easy, B75, NC). DP on bits. |
| 35 min | **LC 268 Missing Number** (Easy, B75, NC). XOR or math. |
| 45 min | **LC 371 Sum of Two Integers** (Med, B75, NC). Bit addition. |

```python
def get_sum(a: int, b: int) -> int:
    mask = 0xFFFFFFFF
    while b != 0:
        carry = (a & b) << 1
        a = (a ^ b) & mask
        b = carry & mask
    return a if a <= 0x7FFFFFFF else ~(a ^ mask)
```

---

## Wednesday — DSA Mock #3 (≤2h)

| Time | Task |
|------|------|
| 45 min | **Mock:** LC 200 Number of Islands (Med) + LC 322 Coin Change (Med). |
| 30 min | Rubric → TRACKER row 3. |
| 45 min | Fix weak area from mock (graph BFS or DP recurrence). |

---

## Thursday — Prefix Sums (≤2h)

| Time | Task |
|------|------|
| 40 min | **LC 560 Subarray Sum Equals K** (Med, NC, ★) — review. |
| 40 min | **LC 238 Product of Array Except Self** (Med, B75, NC). |
| 35 min | **LC 525 Contiguous Array** (Med, NC). Prefix + hash. |

---

## Friday — Recommendation Concepts (≤2h)

| Time | Task |
|------|------|
| 90 min | Two-tower models, candidate generation → ranking → re-ranking pipeline. |
| 20 min | Sketch offline training vs online serving split. |
| 10 min | Note A/B infra requirements. |

---

## Saturday — DSA Mock #4 + Bits Drill (4h)

| Time | Task |
|------|------|
| 45 min | **Mock #4:** LC 295 Find Median from Data Stream (Hard) + LC 49 Group Anagrams (Med). |
| 30 min | Rubric → TRACKER row 4. |
| 45 min | **LC 190 Reverse Bits** (Easy, B75, NC). |
| 45 min | Cold: Single Number, Subarray Sum Equals K, Sum of Two Integers. |
| 45 min | Bit trick sheet: XOR pairs, i & -i, etc. |
| 30 min | Retro. |

---

## Sunday — System Design: Recommendation System E2E (4h)

### Requirements Clarification

| Type | Detail |
|------|--------|
| Functional | Personalized home feed (items), search suggestions, similar items |
| Non-functional | 100M users, 1B impressions/day, <100ms ranking p99 |
| ML | Two-tower retrieval + DLRM ranker, daily retrain |

### Capacity Estimation

- 1B impressions/day ≈ 12k/s peak **120k/s**
- Candidate pool: retrieve 1000 → rank to 50
- Feature lookup: 120k × 200 features × 8 B = **192 MB/s** feature bandwidth
- Embedding index: 100M items × 128 dim × 4 B = **51 GB** (approximate nearest neighbors)

### API Design

```
GET /v1/feed?user_id=&cursor=
  → { "items": [{ "item_id", "score" }], "next_cursor" }

GET /v1/similar/{item_id}
POST /v1/events/impression { "user_id", "item_id", "position", "ts" }
POST /v1/events/click { ... }
```

### Data Model

```
users: user_id, embedding (vector DB)
items: item_id, embedding, metadata
impressions/clicks: Kafka → data lake
user_features (feature store): real-time + batch
experiments: experiment_id, variant, allocation_pct
```

### Mermaid

```mermaid
flowchart TB
    U[User Request] --> CG[Candidate Generation]
    CG --> VDB[(Vector ANN Index)]
    CG --> POP[Popular Fallback]
    CG --> RANK[Ranking Service]
    RANK --> FS[Feature Store]
    RANK --> MM[DLRM Model GPU]
    MM --> RERANK[Business Rules Re-rank]
    RERANK --> U
    IMP[Impression Events] --> K[Kafka]
    K --> LAKE[S3 Data Lake]
    LAKE --> TRAIN[Daily Training Pipeline]
    TRAIN --> VDB
    TRAIN --> MM
```

### Deep Dives

1. **Two-tower retrieval** — user/item embeddings; cosine ANN (HNSW).
2. **Exploration** — epsilon-greedy or Thompson sampling in ranker.
3. **A/B testing** — consistent hashing bucketing; guardrail metrics (latency, revenue).

### Failure Modes

| Failure | Mitigation |
|---------|------------|
| Cold-start user | Popular + onboarding prefs |
| ANN index stale | Blue/green index swap post-train |
| Feature missing | Default values + degrade to popular |
| Ranking timeout | Return retrieval-only candidates |

### 35-Min Mock Script

| Min | You | Probe |
|-----|-----|-------|
| 0–5 | Personalized feed, 100M users, 120k imp/s peak | "New user?" |
| 5–12 | Two-tower retrieval → 1000 candidates in <20ms | "Item cold start?" |
| 12–20 | Feature store join + DLRM rank to 50 | "Real-time features?" |
| 20–28 | Impression/click logging → daily retrain | "Feedback delay?" |
| 28–35 | A/B infra + failure: ANN fallback | "Filter bubble?" |

---

## Week 11 Checklist

- [ ] Bit + prefix problems 109–116
- [ ] 2 DSA mocks (rows 3–4)
- [ ] Recommendation e2e mock complete
- [ ] ★ Single Number, Subarray Sum Equals K
