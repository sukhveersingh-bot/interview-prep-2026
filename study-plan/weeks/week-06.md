# Week 6 — Graphs · CDNs, Idempotency & Chat System

**DSA:** BFS, DFS, topological sort, union-find  
**System Design:** CDNs, idempotency, WhatsApp-style chat  
**Spaced repetition:** 5 from Weeks 3–4

---

## Monday — Graph DFS/BFS + Spaced Rep (≤2h)

| Time | Task |
|------|------|
| 50 min | **Spaced rep:** Validate BST, Serialize BT, Search Rotated, 3Sum, Reorder List. |
| 35 min | **LC 200 Number of Islands** (Med, B75, NC, ★). |
| 30 min | **LC 133 Clone Graph** (Med, B75, NC). |

---

## Tuesday — Topo Sort (≤2h)

| Time | Task |
|------|------|
| 40 min | **LC 207 Course Schedule** (Med, B75, NC, ★). Cycle detection. |
| 40 min | **LC 210 Course Schedule II** (Med, B75, NC). Kahn's algorithm. |
| 35 min | **LC 269 Alien Dictionary** (Hard, NC) — topological from constraints. |

```python
from collections import deque, defaultdict

def can_finish(numCourses: int, prerequisites):
    graph = defaultdict(list)
    indegree = [0] * numCourses
    for a, b in prerequisites:
        graph[b].append(a)
        indegree[a] += 1
    q = deque(i for i in range(numCourses) if indegree[i] == 0)
    seen = 0
    while q:
        node = q.popleft()
        seen += 1
        for nei in graph[node]:
            indegree[nei] -= 1
            if indegree[nei] == 0:
                q.append(nei)
    return seen == numCourses
```

---

## Wednesday — Union-Find & BFS (≤2h)

| Time | Task |
|------|------|
| 35 min | **LC 684 Redundant Connection** (Med, NC). |
| 35 min | **LC 323 Graph Valid Tree** (Med, NC). |
| 45 min | **LC 127 Word Ladder** (Hard, B75, NC). BFS shortest path. |

---

## Thursday — Weighted Graphs (≤2h)

| Time | Task |
|------|------|
| 45 min | **LC 743 Network Delay Time** (Med, B75, NC). Dijkstra. |
| 45 min | **LC 1584 Min Cost to Connect All Points** (Med, B75, NC). MST / Kruskal. |
| 25 min | **LC 417 Pacific Atlantic Water Flow** (Med, B75, NC). Multi-source BFS. |

---

## Friday — System Design: CDNs & Idempotency (≤2h)

### CDNs — 1 Page

**Purpose:** Cache static/dynamic content at edge PoPs; reduce latency and origin load.

**Cache control:** `Cache-Control: max-age`, invalidation via purge API.

**Worked example:** 10 TB video catalog, 80% hits at edge → origin serves 2 TB/day not 10 TB.

### Idempotency — 1 Page

**Idempotency key:** Client sends `Idempotency-Key: uuid` on POST; server stores result keyed by (user, key) for 24h; replays return same response.

```python
def charge(card_id: str, amount: int, idem_key: str) -> dict:
    cached = redis.get(f"idem:{idem_key}")
    if cached:
        return json.loads(cached)
    result = payment_gateway.charge(card_id, amount)
    redis.setex(f"idem:{idem_key}", 86400, json.dumps(result))
    return result
```

---

## Saturday — Graph Marathon (4h)

| Time | Task |
|------|------|
| 60 min | Cold: Number of Islands + Course Schedule + Word Ladder. |
| 45 min | **LC 787 Cheapest Flights Within K Stops** (Med, NC). |
| 45 min | **LC 399 Evaluate Division** (Med, NC). Weighted graph. |
| 45 min | Union-find + BFS pattern flashcards. |
| 25 min | Retro. |

---

## Sunday — System Design: Chat (WhatsApp) (4h)

### Requirements

| Type | Detail |
|------|--------|
| Functional | 1:1 messaging, delivery receipts, online presence, groups (v2) |
| Non-functional | 1B users, 50B messages/day, order per chat, E2E encryption |
| Latency | <300ms delivery p99 |

### Capacity

- 50B messages/day ≈ 580k msg/s avg, peak **1.7M/s**
- 1 KB avg message → 50 TB/day raw → Kafka retention 7 days ≈ **350 TB**

### API

```
WS  /v1/chat/connect
MSG { "to": user_id, "client_msg_id": uuid, "body", "ts" }
ACK { "client_msg_id", "server_seq", "status": "delivered" }
GET /v1/presence?users=id1,id2
```

### Data Model

```
messages (partition: chat_id)
  chat_id, server_seq, sender, body, ts, client_msg_id

user_inbox (Cassandra)
  PK: user_id, SK: ts → message_ref

presence (Redis)
  user_id → { "status": "online", "last_seen": ts }
```

### Mermaid

```mermaid
sequenceDiagram
    participant A as User A
    participant GW as WebSocket GW
    participant MS as Message Service
    participant K as Kafka
    participant B as User B

    A->>GW: send message
    GW->>MS: persist
    MS->>K: append chat_id partition
    K->>GW: deliver to B's connection
    GW->>B: push message
    B->>GW: ACK
    GW->>MS: update receipt
```

### Deep Dives

1. **Message ordering** — per-chat sequence number; partition Kafka by chat_id.
2. **WebSocket scaling** — connection registry in Redis; route via user→server map.
3. **E2E encryption** — server stores ciphertext only; key exchange out of band.

### Failure Modes

- WS disconnect → client retry with `client_msg_id` dedup.
- Kafka partition hot spot (celebrity group) → sub-partition or rate limit.
- Presence flapping → heartbeat debounce 30s.

### 35-Min Mock Script

| Min | Focus | Probe |
|-----|-------|-------|
| 0–5 | 1:1 chat scope, delivery guarantees | "Group chat?" |
| 5–12 | WebSocket + connection registry | "1B connections?" |
| 12–20 | Kafka per-chat ordering | "Exactly-once?" |
| 20–28 | Delivery receipts + idempotent client_msg_id | "Offline users?" |
| 28–35 | Presence in Redis; privacy last-seen | "Multi-device?" |

---

## Week 6 Checklist

- [ ] Graph problems 61–70
- [ ] ★ Number of Islands, Course Schedule
- [ ] Chat system mock complete
