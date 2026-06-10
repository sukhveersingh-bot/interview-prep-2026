# Week 5 — Heaps · Queues/Streaming & News Feed

**DSA:** Heaps, priority queues  
**System Design:** Queues & streaming, news feed  
**Spaced repetition:** 5 from Weeks 2–3

---

## Monday — Heap Basics + Spaced Rep (≤2h)

| Time | Task |
|------|------|
| 50 min | **Spaced rep:** Search Rotated, Koko, Min Window, Daily Temps, Group Anagrams. |
| 30 min | **LC 215 Kth Largest Element in an Array** (Med, B75, NC, ★). |
| 35 min | **LC 973 K Closest Points to Origin** (Med, B75, NC). |

---

## Tuesday — Heap Applications (≤2h)

| Time | Task |
|------|------|
| 40 min | **LC 621 Task Scheduler** (Med, B75, NC). Max-heap + idle math. |
| 40 min | **LC 355 Design Twitter** (Med, B75, NC). Heap for feed merge. |
| 35 min | **LC 1046 Last Stone Weight** (Easy, NC). |

---

## Wednesday — Hard Heaps (≤2h)

| Time | Task |
|------|------|
| 55 min | **LC 295 Find Median from Data Stream** (Hard, B75, NC, ★). Two heaps. |
| 45 min | **LC 23 Merge k Sorted Lists** (Hard, B75, NC). Heap of list heads. |
| 20 min | Implement two-heap median from memory. |

```python
import heapq

class MedianFinder:
    def __init__(self):
        self.small = []  # max-heap via negation
        self.large = []

    def addNum(self, num: int) -> None:
        heapq.heappush(self.small, -num)
        heapq.heappush(self.large, -heapq.heappop(self.small))
        if len(self.large) > len(self.small):
            heapq.heappush(self.small, -heapq.heappop(self.large))

    def findMedian(self) -> float:
        if len(self.small) > len(self.large):
            return float(-self.small[0])
        return (-self.small[0] + self.large[0]) / 2
```

---

## Thursday — More Heap Problems (≤2h)

| Time | Task |
|------|------|
| 40 min | **LC 767 Reorganize String** (Med, NC). |
| 40 min | **LC 692 Top K Frequent Words** (Med, NC). |
| 35 min | **LC 502 IPO** (Hard, NC) — outline greedy + heap. |

---

## Friday — System Design: Queues & Streaming (≤2h)

### 1-Page Summary

**Message queue (SQS/RabbitMQ):** Decouple producers/consumers; at-least-once delivery; consumer ack.

**Log-based streaming (Kafka):** Durable ordered log; consumer groups; replay; retention by time/size.

**Delivery semantics:** At-most-once, at-least-once (+ idempotent consumers), exactly-once (Kafka transactions, complex).

**Worked throughput:**
- 50k events/s, 1 KB each → 50 MB/s ingress
- Kafka: 3 brokers, 12 partitions, replication factor 3

**When Kafka vs SQS:** Kafka for replay, stream processing, high throughput; SQS for simple task queues.

---

## Saturday — Heap Consolidation (4h)

| Time | Task |
|------|------|
| 60 min | Cold: Kth Largest, Median Finder, Merge K Lists. |
| 45 min | **LC 358 Rearrange String k Distance Apart** (Hard, NC). |
| 45 min | **LC 1167 Minimum Cost to Connect Sticks** (Med, NC). |
| 45 min | Compare heap vs quickselect for Top K — write decision tree. |
| 25 min | Week retro. |

---

## Sunday — System Design: News Feed (4h)

### Requirements

| Type | Detail |
|------|--------|
| Functional | Post, follow, personalized home feed, like/comment |
| Non-functional | 300M DAU, 500M posts/day, feed p99 <500ms |
| Scale | Celebrities with 50M followers |

### Capacity

- Posts: 500M/day ≈ 6k writes/s peak **60k/s**
- Feed reads: 5 feeds/user/day × 300M ≈ 1.5B/day ≈ **17k RPS** avg, **170k peak**
- Storage 5 years: 500M × 365 × 5 × 1KB ≈ **900 TB** (with media → object store)

### API

```
POST /v1/posts        { "text", "media_ids" }
GET  /v1/feed?cursor=  → { "items": [...], "next_cursor" }
POST /v1/follow/{user_id}
```

### Data Model

```
users (SQL)
posts: post_id, author_id, content, created_at (Cassandra partition by post_id)
follows: follower_id → [followee_ids] (or graph DB)
feed_cache: user_id → sorted post_ids (Redis)
```

### Mermaid

```mermaid
flowchart TB
    W[Write Post] --> PS[Post Service]
    PS --> CASS[(Cassandra posts)]
    PS --> FAN[Fan-out Worker]
    FAN -->|normal user| Q[Kafka fan-out queue]
    Q --> FC[Feed Cache Redis]
    FAN -->|celebrity| SKIP[Skip fan-out on write]
    R[Read Feed] --> FS[Feed Service]
    FS --> FC
    FS -->|celebrity merge| CASS
```

### Deep Dives

1. **Fan-out on write** — precompute feeds for normal users (<10k followers).
2. **Fan-out on read** — merge for celebrities at read time.
3. **Ranking** — ML ranker on candidate ~500 posts → top 50.

### Failure Modes

- Fan-out lag → stale feed; show indicator.
- Hot celebrity post → read-time merge overload → cache post globally.
- Kafka consumer lag → auto-scale consumers.

### 35-Min Mock Script

| Min | Focus | Probe |
|-----|-------|-------|
| 0–5 | Clarify read vs write QPS | "Real-time feed?" |
| 5–15 | Fan-out on write for normal, read merge for celebs | "50M followers?" |
| 15–22 | Kafka pipeline + Redis feed cache TTL | "Feed consistency?" |
| 22–28 | Ranking service candidate generation | "Chronological only v1?" |
| 28–35 | Failure: fan-out worker down → backlog drain | "Ordering guarantees?" |

---

## Week 5 Checklist

- [ ] Heap problems 51–60
- [ ] ★ Kth Largest, Median Finder
- [ ] News feed design complete
