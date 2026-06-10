# Week 4 — Trees & BST · Consistency Models & Rate Limiter

**DSA:** Trees, BST, traversals  
**System Design:** Consistency models, rate limiter  
**Spaced repetition:** 5 problems from Weeks 1–2

---

## Monday — Tree Basics + Spaced Rep (≤2h)

| Time | Task |
|------|------|
| 50 min | **Spaced rep:** Min Window, Valid Parentheses, Reverse LL, 3Sum, Top K. |
| 25 min | **LC 226 Invert Binary Tree** (Easy, B75, NC). |
| 25 min | **LC 104 Maximum Depth** (Easy, B75, NC). |
| 20 min | **LC 543 Diameter of Binary Tree** (Easy, B75, NC). |

---

## Tuesday — BFS & BST (≤2h)

| Time | Task |
|------|------|
| 35 min | **LC 102 Binary Tree Level Order** (Med, B75, NC). |
| 35 min | **LC 235 Lowest Common Ancestor of BST** (Easy, B75, NC, ★). |
| 40 min | **LC 98 Validate Binary Search Tree** (Med, B75, NC, ★). |
| 10 min | Implement `level_order` from `PLAN.md` §7. |

---

## Wednesday — BST Operations (≤2h)

| Time | Task |
|------|------|
| 40 min | **LC 230 Kth Smallest Element in BST** (Med, B75, NC). Inorder. |
| 40 min | **LC 1008 Construct BST from Preorder** (Med, B75, NC). |
| 35 min | **LC 110 Balanced Binary Tree** (Easy, B75, NC). |

---

## Thursday — Hard Trees (≤2h)

| Time | Task |
|------|------|
| 55 min | **LC 297 Serialize and Deserialize Binary Tree** (Hard, B75, NC, ★). BFS encoding. |
| 45 min | **LC 124 Binary Tree Maximum Path Sum** (Hard, B75, NC). |
| 20 min | Trace edge cases: skewed tree, single node, negative values. |

```python
# BFS serialize
def serialize(root):
    if not root:
        return ""
    from collections import deque
    q, out = deque([root]), []
    while q:
        node = q.popleft()
        if node:
            out.append(str(node.val))
            q.append(node.left)
            q.append(node.right)
        else:
            out.append("#")
    return ",".join(out)
```

---

## Friday — System Design: Consistency Models (≤2h)

### 1-Page Summary

**Strong consistency:** After write completes, all reads see it. Linearizability — ops appear atomic in real-time order.

**Eventual consistency:** Replicas converge; reads may be stale. Common in Dynamo-style systems.

**Causal consistency:** Preserve cause-effect ordering; unrelated ops may be seen differently.

**PACELC:** If Partition → choose A or C; Else → choose Latency or Consistency.

**Read-your-writes:** Session stickiness or `read_consistency=primary` after mutation.

**Worked example — social like count:**
- Strong: always accurate, higher latency (read primary)
- Eventual: ± lag OK, read replica, 10× read scale

---

## Saturday — Tree Practice (4h)

| Time | Task |
|------|------|
| 45 min | **LC 199 Binary Tree Right Side View** (Med, NC). |
| 45 min | **LC 572 Subtree of Another Tree** (Easy, NC). |
| 45 min | Cold re-solve: Validate BST + LCA + Serialize. |
| 45 min | **LC 337 House Robber III** (Med, NC). Tree DP. |
| 40 min | Draw recursion tree for Max Path Sum; explain global max pattern. |
| 20 min | Spaced rep retrospective. |

---

## Sunday — System Design: Rate Limiter (4h)

### Requirements

| Type | Detail |
|------|--------|
| Functional | Limit requests per user/API key per window (e.g. 100 req/min) |
| Non-functional | Distributed, low latency (<5ms), accurate enough, 100k RPS |
| Scale | 10M users, rules per endpoint |

### Capacity

- 100k RPS checks → Redis cluster 3 shards, ~33k ops/shard
- Memory: 10M users × 64 B state ≈ **640 MB**

### API

```
middleware: check_rate_limit(user_id, endpoint) → bool

GET /internal/limit/status?user_id=&endpoint=
  → { "remaining": 42, "reset_at": 1710000000 }
```

### Data Model (Redis)

```
Key: rl:{user_id}:{endpoint}:{window_bucket}
Value: counter (INCR)
TTL: window size

# Sliding window log (accurate)
ZADD rl:log:{user_id} timestamp request_id
ZREMRANGEBYSCORE ... window_start
ZCARD → compare to limit
```

### Mermaid

```mermaid
flowchart LR
    REQ[API Request] --> GW[API Gateway]
    GW --> RL[Rate Limiter Service]
    RL --> R[(Redis Cluster)]
    RL -->|allow| APP[Backend]
    RL -->|deny| E429[429 Too Many Requests]
```

### Deep Dives

1. **Token bucket** — burst allowance, refill rate. Redis Lua script for atomicity.
2. **Fixed vs sliding window** — fixed has boundary spike; sliding window log more accurate.
3. **Global vs per-region** — eventual sync vs local counters (may over-limit briefly).

### Failure Modes

- Redis down → fail open vs fail closed (product decision; payment APIs fail closed).
- Clock skew → use Redis TIME.
- Hot API key → shard by hash(user_id).

### 35-Min Mock Script

| Min | Focus | Probe |
|-----|-------|-------|
| 0–5 | Clarify 100 req/min per user | "Per IP or user?" |
| 5–12 | Token bucket algorithm on whiteboard | "Burst traffic?" |
| 12–20 | Redis INCR + TTL fixed window | "Boundary double limit?" |
| 20–28 | Sliding window log with sorted sets | "Memory cost?" |
| 28–35 | Placement at API gateway; 429 + Retry-After header | "Distributed K8s pods?" |

---

## Week 4 Checklist

- [ ] Tree problems 41–50
- [ ] ★ LCA BST, Validate BST, Serialize/Deserialize
- [ ] Consistency + Rate limiter mocks done
