# Week 2 — Sliding Window, Stacks/Queues, Linked Lists · Caching & SQL vs NoSQL

**DSA:** Sliding window, stacks/queues, linked lists  
**System Design:** Caching, SQL vs NoSQL  
**Hours:** 11h DSA / 7h SD

---

## Monday — Sliding Window (≤2h)

| Time | Task |
|------|------|
| 20 min | Copy window templates from `PLAN.md` §3. Run locally. |
| 35 min | **LC 3 Longest Substring Without Repeating** (Med, B75, NC, ★). |
| 35 min | **LC 121 Best Time to Buy and Sell Stock** (Easy, B75, NC). Track min price. |
| 30 min | **LC 567 Permutation in String** (Med, B75, NC). Fixed window + freq match. |

**Follow-ups:** Variable vs fixed window. "At most K distinct" template.

---

## Tuesday — Sliding Window Hard + Stack Intro (≤2h)

| Time | Task |
|------|------|
| 50 min | **LC 76 Minimum Window Substring** (Hard, B75, NC, ★). |
| 30 min | **LC 239 Sliding Window Maximum** (Hard, B75, NC). Monotonic deque preview. |
| 40 min | **LC 20 Valid Parentheses** (Easy, B75, NC, ★). Stack matching. |

```python
def is_valid(s: str) -> bool:
    pairs = {')': '(', '}': '{', ']': '['}
    stack = []
    for ch in s:
        if ch in pairs:
            if not stack or stack.pop() != pairs[ch]:
                return False
        else:
            stack.append(ch)
    return not stack
```

---

## Wednesday — Stacks & Queues (≤2h)

| Time | Task |
|------|------|
| 35 min | **LC 155 Min Stack** (Med, B75, NC). |
| 35 min | **LC 150 Evaluate Reverse Polish Notation** (Med, B75, NC). |
| 40 min | **LC 739 Daily Temperatures** (Med, B75, NC, ★). Monotonic stack. |
| 10 min | Implement `MyQueue` from `PLAN.md` §4 from memory. |

---

## Thursday — Linked Lists (≤2h)

| Time | Task |
|------|------|
| 25 min | **LC 206 Reverse Linked List** (Easy, B75, NC, ★). |
| 30 min | **LC 21 Merge Two Sorted Lists** (Easy, B75, NC, ★). |
| 25 min | **LC 141 Linked List Cycle** (Easy, B75, NC). Floyd. |
| 35 min | **LC 143 Reorder List** (Med, B75, NC, ★). Find mid, reverse, merge. |

**Reorder List follow-up:** Explain O(1) space approach step-by-step.

---

## Friday — System Design: Caching (≤2h)

| Time | Task |
|------|------|
| 90 min | Study summary below. |
| 20 min | Calculate cache size for news article metadata (worked numbers). |
| 10 min | TRACKER → Caching `attempted`. |

### 1-Page Summary: Caching

**Patterns:**
- **Cache-aside:** App reads cache → miss → read DB → populate cache. Writes update DB then invalidate cache.
- **Write-through:** Write cache + DB synchronously. Stronger consistency, higher write latency.
- **Write-back:** Write cache only; async flush. Fast writes; risk of data loss.

**Eviction:** LRU (common), LFU, TTL. Redis `maxmemory-policy allkeys-lru`.

**Cache stampede:** Many requests on expired hot key → single-flight lock / probabilistic early expiration.

**Worked sizing — article metadata:**
- 50M articles, 500 bytes metadata each → 25 GB raw
- 80/20 rule: cache 20% → 5M keys × 500 B ≈ **2.5 GB** Redis cluster

**Hit ratio target:** >95% for read-heavy; monitor `cache_hit_rate`, `p99_latency`.

---

## Saturday — Linked List + Stack Practice (4h)

| Time | Task |
|------|------|
| 45 min | **LC 19 Remove Nth Node From End** (Med, B75, NC). Dummy head. |
| 45 min | **LC 138 Copy List with Random Pointer** (Med, B75, NC). Hash old→new. |
| 45 min | **LC 84 Largest Rectangle in Histogram** (Hard, B75, NC). |
| 45 min | **LC 146 LRU Cache** (Med, B75, NC). `OrderedDict` or hash+doubly linked. |
| 40 min | **LC 2 Add Two Numbers** (Med, B75, NC). |
| 20 min | Re-attempt Min Window + Reorder List cold. |

**LRU Cache template:**

```python
from collections import OrderedDict

class LRUCache:
    def __init__(self, capacity: int):
        self.cap = capacity
        self.cache = OrderedDict()

    def get(self, key: int) -> int:
        if key not in self.cache:
            return -1
        self.cache.move_to_end(key)
        return self.cache[key]

    def put(self, key: int, value: int) -> None:
        if key in self.cache:
            self.cache.move_to_end(key)
        self.cache[key] = value
        if len(self.cache) > self.cap:
            self.cache.popitem(last=False)
```

---

## Sunday — System Design: SQL vs NoSQL (4h)

| Time | Task |
|------|------|
| 90 min | Study comparison + decision matrix. |
| 60 min | Design data model for Twitter timelines in SQL *and* Cassandra — compare. |
| 45 min | Mermaid + failure modes. |
| 45 min | 35-min mock script aloud. |

### 1-Page Summary: SQL vs NoSQL

| Dimension | SQL (Postgres) | NoSQL (DynamoDB/Cassandra/Mongo) |
|-----------|----------------|----------------------------------|
| Schema | Fixed, joins | Flexible, denormalized |
| Transactions | ACID multi-row | Often single-partition; eventual |
| Scale writes | Vertical + read replicas | Horizontal partition |
| Queries | Ad-hoc SQL | Key/partition access patterns |
| Best for | Ledgers, relations | High write, simple access paths |

**Choose SQL when:** joins, strong consistency, complex queries (payments, inventory).  
**Choose NoSQL when:** predictable partition key access, massive write throughput (feeds, IoT).

### Capacity Example — User profiles

- 100M users, 2 KB profile → 200 GB
- Postgres with read replicas: OK if QPS moderate (~10k reads/s with 5 replicas)
- DynamoDB: partition key `user_id`, on-demand 40k RCU if spiky

### Mermaid

```mermaid
flowchart TB
    subgraph sql [SQL Path]
        APP1[App] --> PG[(Postgres Primary)]
        PG --> RR1[Read Replica]
        PG --> RR2[Read Replica]
    end
    subgraph nosql [NoSQL Path]
        APP2[App] --> DDB[(DynamoDB)]
        DDB --> GS1[GSI email lookup]
    end
```

### Deep Dives

1. **Denormalization in NoSQL** — duplicate author name in every tweet for single-partition read.
2. **Cross-partition transactions** — avoid; use saga pattern.
3. **Change capture** — Debezium CDC from Postgres → search index.

### Failure Modes

- Hot partition in DynamoDB → write sharding (add suffix to key).
- Replica lag in Postgres → stale reads; use primary for read-after-write.
- Schema migration pain in SQL → expand/contract migrations.

### 35-Min Mock Script

| Min | Focus | Probe |
|-----|-------|-------|
| 0–5 | Clarify: read-heavy social profiles, 100M users | "Consistency requirements?" |
| 5–12 | SQL schema: users, indexes on email | "Scale writes?" |
| 12–20 | Pivot: DynamoDB partition key design + GSI | "Query by email?" |
| 20–28 | Tradeoffs table; when you'd hybrid (SQL ledger + NoSQL feed) | "Payment data?" |
| 28–35 | Failure: hot key → salting strategy | "Migration path from SQL?" |

---

## Week 2 Checklist

- [ ] 15 problems (TRACKER 16–30)
- [ ] ★: Longest Substring, Min Window, Valid Parentheses, Daily Temps, Reverse LL, Merge LL, Reorder LL
- [ ] Caching + SQL vs NoSQL summaries complete
- [ ] LRU Cache implemented and tested
