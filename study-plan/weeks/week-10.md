# Week 10 — Intervals, Monotonic Stack + Mocks · Feature Store & Uber Dispatch

**DSA:** Intervals, monotonic stack, **2× timed mocks**  
**System Design:** Feature store, Uber dispatch  
**Spaced repetition:** 5 from Weeks 7–8

---

## Monday — Intervals + Spaced Rep (≤2h)

| Time | Task |
|------|------|
| 40 min | **Spaced rep:** House Robber, Coin Change, LIS, Subsets, Course Schedule. |
| 40 min | **LC 56 Merge Intervals** (Med, B75, NC, ★). |
| 35 min | **LC 57 Insert Interval** (Med, B75, NC). |

---

## Tuesday — Intervals Practice (≤2h)

| Time | Task |
|------|------|
| 40 min | **LC 435 Non-overlapping Intervals** (Med, B75, NC). Greedy by end time. |
| 40 min | **LC 253 Meeting Rooms II** (Med, B75, NC, ★). Min-heap of end times. |
| 35 min | **LC 252 Meeting Rooms** (Easy, B75, NC). |

---

## Wednesday — DSA Mock #1 (≤2h)

| Time | Task |
|------|------|
| 45 min | **Timed mock (voice record):** LC 3 Longest Substring (Med) + LC 15 3Sum (Med). |
| 30 min | Self-grade with rubric below. |
| 45 min | Re-solve missed problem cold; write what broke. |

### Mock Rubric (score 1–4 each, target ≥14/16)

| Criterion | 1 | 2 | 3 | 4 |
|-----------|---|---|---|---|
| **Communication** | Silent | Partial | Clear | Structured + checks |
| **Correctness** | Wrong | Partial pass | Main cases | All + clean code |
| **Complexity** | Missing | Wrong | Correct | + tradeoffs |
| **Edge cases** | Ignored | Mentioned | Most handled | Proactive tests |

Log scores in `TRACKER.md` DSA Mock table row 1.

---

## Thursday — Monotonic Stack (≤2h)

| Time | Task |
|------|------|
| 40 min | **LC 739 Daily Temperatures** (Med, B75, NC, ★) — review. |
| 45 min | **LC 84 Largest Rectangle in Histogram** (Hard, B75, NC, ★). |
| 30 min | **LC 853 Car Fleet** (Med, B75, NC). |

```python
def largest_rectangle_area(heights):
    stack = []
    best = 0
    for i, h in enumerate(heights + [0]):
        while stack and heights[stack[-1]] > h:
            H = heights[stack.pop()]
            W = i if not stack else i - stack[-1] - 1
            best = max(best, H * W)
        stack.append(i)
    return best
```

---

## Friday — Feature Store Fundamentals (≤2h)

| Time | Task |
|------|------|
| 90 min | Study online vs offline stores, point-in-time joins, Feast/Tecton concepts. |
| 20 min | Define 5 features for ride-matching use case. |
| 10 min | TRACKER → Feature store `attempted`. |

---

## Saturday — DSA Mock #2 + Stack Drill (4h)

| Time | Task |
|------|------|
| 45 min | **Timed mock #2:** LC 76 Min Window (Hard) + LC 56 Merge Intervals (Med). |
| 30 min | Rubric self-grade → TRACKER row 2. |
| 45 min | **LC 907 Sum of Subarray Minimums** (Med, NC). |
| 45 min | Cold: Largest Rectangle + Meeting Rooms II. |
| 45 min | Interval + stack pattern 1-pager. |
| 30 min | Retro. |

---

## Sunday — System Design: Feature Store + Uber Dispatch (4h)

### Part A — Feature Store (2h)

#### Requirements

| Type | Detail |
|------|--------|
| Functional | Register features, batch backfill, online low-latency serve, point-in-time training export |
| Non-functional | 10k features, 1M entities, online p99 <10ms, offline TB-scale |
| Correctness | No future leakage in training sets |

#### Capacity

- Online: 1M users × 200 features × 8 B avg = **1.6 GB** hot (Redis cluster)
- Offline: 1B rows/day × 1 KB = **1 TB/day** in S3 + Spark

#### API

```
POST /v1/features
  { "name", "entity", "dtype", "freshness_sla" }

GET  /v1/online?entity_id=&features=f1,f2
POST /v1/training/export { "snapshot_ts", "feature_list", "label_table" }
```

#### Mermaid

```mermaid
flowchart LR
    EVT[Event Stream] --> FW[Feature Worker]
    FW --> OFF[(Offline Store S3)]
    FW --> ON[(Online Redis)]
    TR[Trainer] --> OFF
    TR --> PIT[Point-in-Time Join]
    SERV[Model Server] --> ON
```

#### Deep Dives

1. Point-in-time join — `as_of` timestamp per entity row.
2. Dual write — streaming update to online + append offline.
3. Feature versioning — train on v3, serve v3; shadow v4.

---

### Part B — Uber Dispatch (2h)

#### Requirements

- Match riders to drivers <30s, ETA accuracy, surge pricing, 10M rides/day

#### Capacity

- 10M rides/day ≈ 115 rides/s peak **1k/s**
- 5M active drivers, location update every 4s → **1.25M updates/s** (heavy)

#### API

```
POST /v1/ride/request  { "rider_id", "pickup", "dropoff" }
POST /v1/driver/location { "driver_id", "lat", "lng", "ts" }
GET  /v1/ride/{id}/status
```

#### Data Model

```
driver_locations (Redis GEO + TTL)
ride_requests (SQL): status state machine
surge_cells: geohash → multiplier
```

#### Mermaid

```mermaid
flowchart TB
    R[Rider App] --> MS[Matching Service]
    MS --> GEO[Geospatial Index]
    D[Driver App] --> LS[Location Ingest]
    LS --> K[Kafka location stream]
    K --> GEO
    MS --> SURGE[Surge Pricing]
    MS --> DISPATCH[Dispatch Worker]
```

#### Failure Modes

- Stale driver location → TTL 30s; require heartbeat.
- Split-brain matching → optimistic lock on driver_id.
- Surge flash → cap multiplier; cell-level smoothing.

#### 35-Min Mock Script (Uber)

| Min | Focus | Probe |
|-----|-------|-------|
| 0–5 | Match rider in 30s, 1M location updates/s | "Pool rides?" |
| 5–12 | Geohash grid + Redis GEO radius query | "Dense downtown?" |
| 12–20 | Matching: filter available → rank by ETA | "Fairness?" |
| 20–28 | Surge by cell demand/supply ratio | "Driver opt-out?" |
| 28–35 | Kafka location pipeline + eventual consistency | "Rider safety?" |

---

## Week 10 Checklist

- [ ] Intervals + mono stack problems 101–108
- [ ] 2 DSA mocks scored in TRACKER
- [ ] Feature store + Uber dispatch documented
- [ ] ★ Merge Intervals, Meeting Rooms II, Largest Rectangle
