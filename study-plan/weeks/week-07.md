# Week 7 — Backtracking & Tries · Observability & Notification System

**DSA:** Backtracking, tries  
**System Design:** Observability, notification system  
**Spaced repetition:** 5 from Weeks 4–5

---

## Monday — Backtracking Intro + Spaced Rep (≤2h)

| Time | Task |
|------|------|
| 50 min | **Spaced rep:** Median Finder, Kth Largest, LCA BST, Course Schedule, Min Window. |
| 35 min | **LC 78 Subsets** (Med, B75, NC, ★). |
| 30 min | **LC 39 Combination Sum** (Med, B75, NC, ★). |

---

## Tuesday — Backtracking Practice (≤2h)

| Time | Task |
|------|------|
| 40 min | **LC 46 Permutations** (Med, B75, NC). |
| 40 min | **LC 90 Subsets II** (Med, B75, NC). Sort + skip dupes. |
| 35 min | **LC 79 Word Search** (Med, B75, NC). |

```python
def combination_sum(candidates, target):
    candidates.sort()
    res = []
    def dfs(i, path, rem):
        if rem == 0:
            res.append(path[:])
            return
        if rem < 0 or i == len(candidates):
            return
        dfs(i, path, rem)  # skip
        path.append(candidates[i])
        dfs(i, path, rem - candidates[i])  # reuse
        path.pop()
    dfs(0, [], target)
    return res
```

---

## Wednesday — Hard Backtracking (≤2h)

| Time | Task |
|------|------|
| 45 min | **LC 131 Palindrome Partitioning** (Med, B75, NC). |
| 45 min | **LC 17 Letter Combinations of Phone Number** (Med, B75, NC). |
| 25 min | **LC 51 N-Queens** (Hard, B75, NC) — implement if time. |

---

## Thursday — Tries (≤2h)

| Time | Task |
|------|------|
| 40 min | **LC 208 Implement Trie** (Med, B75, NC, ★). |
| 40 min | **LC 211 Design Add and Search Words** (Med, B75, NC). DFS wildcard. |
| 35 min | **LC 212 Word Search II** (Hard, B75, NC, ★). Trie + board DFS. |

---

## Friday — System Design: Observability (≤2h)

### 1-Page Summary

**Three pillars:**
- **Metrics** — time-series (Prometheus): RPS, latency histograms, error rate.
- **Logs** — structured JSON (ELK/Loki): request_id correlation.
- **Traces** — distributed spans (Jaeger/OpenTelemetry): find slow hop.

**SLI/SLO/SLA:**
- SLI: `p99 latency < 500ms`
- SLO: 99.9% of requests meet SLI over 30 days
- Error budget: 0.1% × 30d → ~43 min downtime/month

**Alerting:** Page on SLO burn rate; avoid alert fatigue.

**Worked example:** 100k RPS, 0.1% error → 100 errors/s → alert if sustained 5 min.

---

## Saturday — Backtracking + Trie Drill (4h)

| Time | Task |
|------|------|
| 60 min | Cold: Subsets, Combination Sum, Implement Trie. |
| 45 min | **LC 40 Combination Sum II** (Med, B75, NC). |
| 45 min | **LC 22 Generate Parentheses** (Med, B75, NC). |
| 45 min | Word Search II — re-implement with pruning. |
| 25 min | Retro. |

---

## Sunday — System Design: Notification System (4h)

### Requirements

| Type | Detail |
|------|--------|
| Functional | Push/email/SMS, templates, user preferences, scheduling |
| Non-functional | 1B notifications/day, multi-channel, at-least-once |
| Priority | OTP > transactional > marketing |

### Capacity

- 1B/day ≈ 12k/s avg, peak **120k/s**
- Email: batch; Push: real-time queue; SMS: rate-limited provider

### API

```
POST /v1/notifications
  { "user_id", "channel": "push|email|sms", "template_id", "payload", "priority" }

GET  /v1/users/{id}/preferences
PUT  /v1/users/{id}/preferences  { "marketing": false, "channels": {...} }
```

### Data Model

```
notifications (Kafka topic by priority)
templates (SQL)
user_preferences (SQL / Redis cache)
delivery_log (partition by user_id, dedupe key)
```

### Mermaid

```mermaid
flowchart LR
    API[Notification API] --> R[Priority Router]
    R --> H[High Priority Queue]
    R --> L[Low Priority Queue]
    H --> PW[Push Worker]
    L --> EW[Email Batch Worker]
    PW --> FCM[FCM/APNs]
    EW --> SES[SES]
    PW --> DL[Delivery Log]
```

### Deep Dives

1. **Priority queues** — separate Kafka topics; scale workers independently.
2. **Template rendering** — cache compiled templates; sandbox Jinja.
3. **User quiet hours** — scheduler delays low-priority until window.

### Failure Modes

- Provider throttle → exponential backoff + dead letter queue.
- Duplicate delivery → idempotency key per (user, event_id, channel).
- Preference race → read preferences at send time.

### 35-Min Mock Script

| Min | Focus | Probe |
|-----|-------|-------|
| 0–5 | Channels, volume, priority | "Marketing opt-out?" |
| 5–12 | API + preference store | "Quiet hours?" |
| 12–20 | Kafka priority topics + workers | "OTP latency SLA?" |
| 20–28 | Idempotent delivery log | "Exactly-once?" |
| 28–35 | Observability: delivery rate SLI, DLQ replay | "Bounce handling?" |

---

## Week 7 Checklist

- [ ] Backtracking + trie problems 71–80
- [ ] ★ Subsets, Combination Sum, Implement Trie, Word Search II
- [ ] Notification system mock done
