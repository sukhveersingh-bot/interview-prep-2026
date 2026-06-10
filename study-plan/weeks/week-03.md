# Week 3 — Binary Search · Sharding/Replication & URL Shortener

**DSA:** Binary search + variants  
**System Design:** Sharding & replication, URL shortener  
**Spaced repetition:** 5 problems from Week 1

---

## Monday — Binary Search Basics + Spaced Rep (≤2h)

| Time | Task |
|------|------|
| 25 min | **Spaced rep (cold):** 3Sum, Group Anagrams, Top K Frequent — 25 min each, stop at 75 min. |
| 20 min | BS templates from `PLAN.md` §6. |
| 25 min | **LC 704 Binary Search** (Easy, B75, NC). |
| 25 min | **LC 35 Search Insert Position** (Easy, B75, NC). = `lower_bound`. |

---

## Tuesday — Rotated Array BS (≤2h)

| Time | Task |
|------|------|
| 40 min | **LC 153 Find Minimum in Rotated Sorted Array** (Med, B75, NC, ★). |
| 40 min | **LC 33 Search in Rotated Sorted Array** (Med, B75, NC, ★). |
| 35 min | **LC 981 Time Based Key-Value Store** (Med, B75, NC). BS on timestamp list. |

**Follow-up:** How to distinguish which half is sorted in rotated search?

---

## Wednesday — BS on Answer (≤2h)

| Time | Task |
|------|------|
| 45 min | **LC 875 Koko Eating Bananas** (Med, B75, NC). |
| 45 min | **LC 1011 Capacity To Ship Packages** (Med, NC). |
| 25 min | **LC 162 Find Peak Element** (Med, NC). |
| 5 min | Write generic `feasible(x)` BS template in notebook. |

```python
def bs_on_answer(lo: int, hi: int, feasible) -> int:
    while lo < hi:
        mid = (lo + hi) // 2
        if feasible(mid):
            hi = mid
        else:
            lo = mid + 1
    return lo
```

---

## Thursday — Hard BS + Spaced Rep Finish (≤2h)

| Time | Task |
|------|------|
| 50 min | **LC 4 Median of Two Sorted Arrays** (Hard, B75, NC). Partition approach. |
| 25 min | **Spaced rep:** Two Sum II + Longest Consecutive — cold. |
| 40 min | **LC 410 Split Array Largest Sum** (Hard, NC) — outline + BS on answer. |

---

## Friday — System Design: Sharding & Replication (≤2h)

### 1-Page Summary

**Replication:** Leader-follower (writes to leader, async/sync replicate). Multi-leader (conflict resolution). Leaderless (quorum reads/writes).

**Quorum:** N replicas, write W, read R. Strong if W + R > N. Example N=3, W=2, R=2.

**Sharding strategies:**
- **Range:** user_id 1–1M → shard1. Risk: hot ranges.
- **Hash:** `hash(user_id) % N`. Even distribution; range queries hard.
- **Consistent hash:** minimal reshuffle when adding nodes.

**Worked example — 1B users, 2 KB record:**
- Total 2 TB → 20 shards × 100 GB each
- 10k writes/s peak → 500 writes/s/shard (manageable)

---

## Saturday — DSA Consolidation (4h)

| Time | Task |
|------|------|
| 60 min | Re-do ★ rotated array pair from memory. |
| 45 min | **LC 74 Search 2D Matrix** (Med, B75, NC). |
| 45 min | Mock mini-set: Koko + Search Rotated + Binary Search (75 min total). |
| 60 min | Median of Two Sorted Arrays — re-watch solution, re-implement with comments. |
| 30 min | Week retrospective + TRACKER spaced rep log (target 4/5 mastered). |

---

## Sunday — System Design: URL Shortener (4h)

### Requirements Clarification

| Type | Requirement |
|------|-------------|
| Functional | Shorten URL, redirect, optional custom alias, analytics (click count) |
| Non-functional | 100M URLs, 1000:1 read:write, <100ms redirect p99, 99.99% availability |
| Out of scope | User accounts v1, link expiration v1 |

### Capacity Estimation

- 100M URLs over 5 years → ~0.6 writes/s average; peak 10× → **6 writes/s** (low)
- Reads: 600 reads/s avg, peak **6,000 RPS**
- Storage: 100M × (7 char ID + 2 KB long URL + metadata 100 B) ≈ **210 GB**
- Cache: 20% hot URLs → 20M × 2 KB ≈ **40 GB** Redis

### API Design

```
POST /api/v1/urls
  { "long_url": "https://...", "custom_alias": "optional" }
  → 201 { "short_url": "https://go.ly/abc1234", "expires_at": null }

GET  /abc1234
  → 302 Location: long_url  (or 404)

GET  /api/v1/urls/{id}/stats
  → 200 { "clicks": 45231, "last_clicked": "..." }
```

### Data Model

```sql
-- Postgres for durability + analytics
CREATE TABLE urls (
  id          BIGSERIAL PRIMARY KEY,
  short_code  VARCHAR(8) UNIQUE NOT NULL,
  long_url    TEXT NOT NULL,
  created_at  TIMESTAMPTZ DEFAULT now(),
  click_count BIGINT DEFAULT 0
);
CREATE INDEX idx_short_code ON urls(short_code);
```

**Counter table** for base-62 encoding (distributed ID):

```sql
CREATE TABLE counters (id SERIAL PRIMARY KEY);
-- short_code = base62(counter_id)
```

### Mermaid

```mermaid
sequenceDiagram
    participant U as User
    participant LB as Load Balancer
    participant API as Write API
    participant DB as Postgres
    participant C as Redis Cache
    participant R as Redirect Service

    U->>LB: POST long URL
    LB->>API: create
    API->>DB: insert + get counter
    API-->>U: short URL

    U->>R: GET /abc1234
    R->>C: lookup
    alt cache hit
        C-->>R: long URL
    else miss
        R->>DB: select
        DB-->>R: long URL
        R->>C: populate
    end
    R-->>U: 302 redirect
```

### Deep Dives

1. **Base62 encoding** — `0-9a-zA-Z`, 7 chars → 62^7 ≈ 3.5 trillion IDs.
2. **Collision handling** — DB unique constraint + retry on conflict; or pre-allocated counter ranges per writer.
3. **Analytics at scale** — async Kafka click stream → Flink aggregation; don't sync-increment on hot links.

### Failure Modes

| Failure | Mitigation |
|---------|------------|
| Cache miss storm | Single-flight, TTL jitter |
| DB primary down | Failover replica, brief write outage |
| Counter hotspot | Range allocation per API instance |
| Malicious long URLs | SSRF scan, blocklist |

### 35-Min Mock Script

| Min | You | Probe |
|-----|-----|-------|
| 0–5 | Clarify read-heavy, global users | "Custom aliases?" |
| 5–12 | Capacity math: 6k peak RPS, 210 GB | "How many servers?" |
| 12–18 | Write path: counter → base62 → Postgres | "Collision?" |
| 18–25 | Read path: Redis cache-aside, 302 | "Cache invalidation?" |
| 25–30 | Analytics via Kafka async | "Real-time click count?" |
| 30–35 | Multi-region: CRDT or global counter service | "Redirect latency EU vs US?" |

---

## Week 3 Checklist

- [ ] BS problems 31–40 attempted
- [ ] Spaced rep 5/5 logged
- [ ] URL shortener mock complete
- [ ] Sharding/replication summary in notebook
