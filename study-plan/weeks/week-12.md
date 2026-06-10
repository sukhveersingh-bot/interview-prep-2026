# Week 12 — Full Review, Weak-Area Drilling + Mocks · ML Pipeline & Payment System

**DSA:** Review, weak-area drilling, **2× timed mocks**  
**System Design:** ML training pipeline, payment system, distributed cache review  
**Spaced repetition:** 5 from Weeks 8–10 (weakest TRACKER rows)

---

## Monday — Weak-Area Audit + Spaced Rep (≤2h)

| Time | Task |
|------|------|
| 20 min | Sort `TRACKER.md` by status; list bottom 10 problems. |
| 60 min | **Spaced rep (5 cold):** pick from weeks 8–10 gaps — 25 min each, stop at 2h. |
| 40 min | Re-read pattern templates for your 3 weakest topics in `PLAN.md`. |

---

## Tuesday — Targeted Drilling (≤2h)

| Time | Task |
|------|------|
| 40 min | Weak area #1: 2 problems from that topic (from PLAN problem bank). |
| 40 min | Weak area #2: 2 problems. |
| 35 min | **LC 37 Sudoku Solver** (Hard, NC) OR hardest unmastered ★ problem. |
| 5 min | Update TRACKER statuses. |

---

## Wednesday — DSA Mock #5 (≤2h)

| Time | Task |
|------|------|
| 45 min | **Mock #5:** LC 33 Search Rotated Array (Med) + LC 124 Max Path Sum (Hard). |
| 30 min | Rubric → TRACKER row 5. Target ≥14/16. |
| 45 min | Narrate solution recordings aloud; fix communication gaps. |

---

## Thursday — Mixed Review Set (≤2h)

| Time | Task |
|------|------|
| 35 min | **LC 347 Top K Frequent** (Med) — warm. |
| 35 min | **LC 72 Edit Distance** (Med) — warm. |
| 45 min | Random ★ problem roulette: roll d6 for topic, solve 1 cold. |
| 5 min | Finalize "interview day" problem list (15 ★ across topics). |

**Your 15 ★ interview-day set (default):**
3Sum, Min Window, Validate BST, Serialize BT, Number of Islands, Course Schedule, House Robber, Coin Change, LIS, Merge Intervals, Largest Rectangle, Group Anagrams, Word Search II, Search Rotated Array, Subarray Sum Equals K.

---

## Friday — Payment System Fundamentals (≤2h)

| Time | Task |
|------|------|
| 90 min | Study ledger design, double-entry, idempotency, PCI scope. |
| 20 min | Work capacity: 50M transactions/day. |
| 10 min | Note reconciliation + chargeback flows. |

**Capacity:** 50M/day ≈ 580/s peak **6k/s** — shard ledger by `account_id`.

---

## Saturday — DSA Mock #6 + Final Drill (4h)

| Time | Task |
|------|------|
| 45 min | **Mock #6 (final):** LC 297 Serialize Deserialize BT (Hard) + LC 253 Meeting Rooms II (Med). |
| 30 min | Rubric → TRACKER row 6. |
| 60 min | Full ★ set speed run: 15 min each on 3 problems you choose. |
| 45 min | Review all 6 mock scores; pattern gap analysis 1 page. |
| 60 min | **Behavioral prep:** 5 STAR stories (conflict, failure, leadership, tradeoff, ML prod). |
| 20 min | Week 12 retrospective + graduation checklist. |

---

## Sunday — System Design: ML Training Pipeline + Payment System (4h)

### Part A — ML Training Pipeline with Experiment Tracking (2h)

#### Requirements

| Type | Detail |
|------|--------|
| Functional | Data ingest, feature eng, train, eval, register model, reproducible experiments |
| Non-functional | 10 TB training data, daily retrain, 50 parallel experiments |
| Tracking | Metrics, params, artifacts, lineage |

#### Capacity

- 10 TB/day incremental → S3 + Iceberg
- Training cluster: 20× 8×A100 nodes for 4h daily window
- Experiment metadata: 50 runs/day × 1 MB artifacts index = negligible Postgres

#### API

```
POST /v1/experiments { "name", "config" }
POST /v1/runs/{exp_id}/start
POST /v1/runs/{run_id}/log_metric { "key", "value", "step" }
POST /v1/runs/{run_id}/log_artifact { "path" }
POST /v1/models/register { "run_id", "stage": "staging|prod" }
```

#### Data Model

```
experiments, runs, metrics (ts), params (kv), artifacts (s3_uri)
datasets: version_hash, snapshot_path (DVC/Delta)
model_registry: name, version, stage, metrics_summary
```

#### Mermaid

```mermaid
flowchart LR
    DATA[S3 Data Lake] --> FE[Feature Eng Spark]
    FE --> TR[Training K8s Job]
    TR --> MLF[MLflow / W&B]
    TR --> REG[Model Registry]
    REG --> DEPLOY[Deployment Pipeline]
    ORCH[Airflow/Prefect] --> FE
    ORCH --> TR
    GIT[Git SHA] --> TR
```

#### Deep Dives

1. **Reproducibility** — pin data version + code SHA + seed + docker image.
2. **Parallel hyperparameter sweeps** — Optuna/Ray Tune on K8s.
3. **Promotion gate** — offline metrics + shadow prod + canary 5%.

#### Failure Modes

- Training data skew → validation split by time.
- Experiment orphan GPUs → job TTL + quota per team.
- Artifact bloat → lifecycle policy on S3.

#### 35-Min Mock Script (ML Pipeline)

| Min | Focus | Probe |
|-----|-------|-------|
| 0–5 | Daily retrain, experiment tracking | "Real-time training?" |
| 5–12 | Orchestration: Airflow DAG stages | "10 TB feature eng?" |
| 12–20 | MLflow metrics/params/artifacts | "Reproducibility?" |
| 20–28 | Model registry staging → canary | "Rollback?" |
| 28–35 | Failure: bad deploy → auto rollback on SLI burn | "Data versioning?" |

---

### Part B — Payment System (2h)

#### Requirements

| Type | Detail |
|------|--------|
| Functional | Charge, refund, transfer, ledger balance, statements |
| Non-functional | ACID, exactly-once money movement, 6k TPS peak, PCI DSS |
| Compliance | Audit trail, idempotent API |

#### Capacity

- 6k TPS peak writes
- Ledger: append-only; 7-year retention
- 100M accounts × 1 KB metadata = 100 GB

#### API

```
POST /v1/payments
  Headers: Idempotency-Key
  { "from_account", "to_account", "amount_cents", "currency" }
  → 201 { "payment_id", "status" }

POST /v1/refunds { "payment_id", "amount_cents" }
GET  /v1/accounts/{id}/balance
```

#### Data Model (double-entry)

```sql
CREATE TABLE ledger_entries (
  entry_id     UUID PRIMARY KEY,
  txn_id       UUID NOT NULL,
  account_id   UUID NOT NULL,
  debit_cents  BIGINT DEFAULT 0,
  credit_cents BIGINT DEFAULT 0,
  created_at   TIMESTAMPTZ NOT NULL
);
-- SUM(debit - credit) per account = balance
CREATE TABLE payments (
  payment_id UUID PRIMARY KEY,
  idempotency_key TEXT UNIQUE,
  status TEXT,
  created_at TIMESTAMPTZ
);
```

#### Mermaid

```mermaid
sequenceDiagram
    participant C as Client
    participant API as Payment API
    participant L as Ledger Service
    participant DB as Postgres Primary
    participant Q as Outbox Queue

    C->>API: POST /payments + Idempotency-Key
    API->>DB: begin txn
    API->>L: double-entry rows
    L->>DB: insert ledger_entries
    API->>DB: outbox event
    API->>DB: commit
    Q->>DB: poll outbox
    Q->>C: webhook payment.completed
```

#### Deep Dives

1. **Idempotency** — unique (client, key) → stored response 24h.
2. **Outbox pattern** — reliable publish after DB commit.
3. **Sharding** — account_id hash; cross-shard transfers via escrow account.

#### Failure Modes

| Failure | Mitigation |
|---------|------------|
| Double charge | Idempotency + DB unique constraint |
| Partial failure | Saga with compensating entries |
| Primary DB down | Fail closed; queue requests briefly |
| Reconciliation mismatch | Nightly batch compare with processor |

#### 35-Min Mock Script (Payment)

| Min | Focus | Probe |
|-----|-------|-------|
| 0–5 | Money movement, ACID, 6k TPS | "International?" |
| 5–12 | Double-entry ledger schema | "Balance query?" |
| 12–20 | Idempotency-Key flow | "Retry storm?" |
| 20–28 | Outbox + webhook delivery | "Exactly-once?" |
| 28–35 | Sharding by account; refund saga | "Chargebacks?" |

---

### Distributed Cache Review (15 min)

Skim Week 2 caching + Week 6 CDN notes. Be ready to combine: Redis cluster for session + feed + rate limit; CDN for static; cache-aside everywhere.

---

## Graduation Checklist

- [ ] 100+ problems attempted, 60+ mastered (TRACKER)
- [ ] All 15 DSA topics have ★ mastered
- [ ] 6 DSA mocks ≥14/16 average on last 2
- [ ] 10+ SD designs deliverable in 35 min (TRACKER SD rows)
- [ ] AI designs: RAG, LLM serving, feature store, recsys, ML pipeline
- [ ] Classic designs: URL shortener, rate limiter, news feed, chat, notifications, Uber, payment
- [ ] 5 STAR behavioral stories written
- [ ] `PLAN.md` 4-week MVP reviewed if short on time

**You are interview-ready when:** 2 consecutive mock days (DSA + SD back-to-back) feel boring.

---

## Post-Plan Maintenance

- **Weekly:** 3 problems + 1 SD whiteboard (even after offers).
- **Pre-interview night:** 2 easy warm-ups + sleep; no new topics.
