# Week 1 — Arrays, Two Pointers, Hashing · Scaling & Load Balancing

**DSA:** Arrays/strings, two pointers, hashing  
**System Design:** Scaling basics, load balancing  
**Hours:** 5×2h weekdays + 2×4h weekend = 18h (11h DSA / 7h SD)

---

## Monday — Two Pointers Foundations (≤2h)

| Time | Task |
|------|------|
| 20 min | Read pattern in `PLAN.md` §1. Copy templates into `notes/dsa/two_pointers.py`. Run `python notes/dsa/two_pointers.py`. |
| 25 min | Watch NeetCode "Two Pointers" intro (1.5× speed). Sketch opposite-pointer vs fast/slow on paper. |
| 35 min | **LC 125 Valid Palindrome** (Easy, B75, NC). Skip non-alnum in-place. |
| 35 min | **LC 167 Two Sum II** (Med, B75, NC, ★). Opposite pointers on sorted array. |
| 5 min | Update `TRACKER.md` rows 2–3. |

**Pattern recap:** Sorted array pair sum → `left=0, right=n-1`, move pointer that moves sum toward target.

**Must-master ★:** Two Sum II — follow-ups: What if inputs unsorted? (hash map O(n)). What if need all pairs? (sort + two pointers with dedup).

**Write-up prompt (include in notebook):**
- Time/space for Two Sum II?
- How do you avoid duplicate triplets in 3Sum (preview)?

---

## Tuesday — Two Pointers Practice (≤2h)

| Time | Task |
|------|------|
| 15 min | Re-implement `two_sum_sorted` from memory. No peeking. |
| 45 min | **LC 15 3Sum** (Med, B75, NC, ★). Sort + fix `i` + two pointers; skip duplicates. |
| 40 min | **LC 11 Container With Most Water** (Med, B75, NC, ★). Greedy pointer move. |
| 20 min | **LC 283 Move Zeroes** (Easy, NC). In-place compaction (write pointer). |

**Follow-ups for 3Sum:**
- k-Sum generalization (recursive + two pointers at base).
- 3Sum Closest — track min delta instead of recording triplets.

**Edge cases checklist:** All zeros, all negative, duplicate values, empty array.

---

## Wednesday — Hashing Foundations (≤2h)

| Time | Task |
|------|------|
| 20 min | Copy hashing templates from `PLAN.md` §2. Run locally. |
| 30 min | **LC 217 Contains Duplicate** (Easy, B75, NC). Set vs sort tradeoff. |
| 30 min | **LC 242 Valid Anagram** (Easy, B75, NC). `Counter` comparison. |
| 35 min | **LC 49 Group Anagrams** (Med, B75, NC, ★). Key = sorted tuple or char count tuple. |
| 5 min | TRACKER rows 9–11. |

```python
# Anagram key without sorting — O(k) per string
def count_key(s: str) -> tuple:
    counts = [0] * 26
    for ch in s:
        counts[ord(ch) - ord('a')] += 1
    return tuple(counts)
```

**Follow-ups:** Group Anagrams — what if Unicode? (use `Counter` or normalized codepoints). Anagram in sliding window context (Week 2).

---

## Thursday — Hashing Practice (≤2h)

| Time | Task |
|------|------|
| 40 min | **LC 347 Top K Frequent Elements** (Med, B75, NC, ★). Bucket sort or `heapq.nlargest`. |
| 40 min | **LC 128 Longest Consecutive Sequence** (Med, B75, NC, ★). Hash set + only start streak at sequence min. |
| 30 min | **LC 1 Two Sum** (Easy, B75, NC). Dict `value → index`. |
| 10 min | Flashcard: when hashing beats two pointers (unsorted data, O(1) lookup need). |

**Top K follow-ups:** O(n log k) heap vs O(n) quickselect. What if k is huge?

**Longest Consecutive follow-ups:** Union-find alternative. Streaming version?

---

## Friday — System Design: Scaling Basics (≤2h)

| Time | Task |
|------|------|
| 90 min | Read 1-page summary below. Draw request flow: client → LB → app → DB on paper. |
| 20 min | List 5 interview questions you'd ask for any design ("functional vs non-functional"). |
| 10 min | Mark TRACKER SD row "Scaling basics" → `attempted`. |

### 1-Page Summary: Scaling Basics

**Vertical scaling (scale up):** Bigger machine — more CPU/RAM. Simple, no distributed complexity. Hits hardware ceiling; single point of failure.

**Horizontal scaling (scale out):** More machines behind a load balancer. Required for high availability and elastic growth. Needs **stateless** app tier (session in Redis/JWT).

**Key metrics (worked example — image API):**
- 10M DAU, 20 requests/user/day → 200M requests/day
- Average RPS = 200M / 86,400 ≈ **2,315 RPS**
- Peak (3×) ≈ **7,000 RPS**
- If one app server handles 500 RPS → need **~14 instances** at peak (+ buffer → 20)

**Stateful vs stateless:**
- Stateless: any server can serve any request → easy horizontal scale.
- Stateful: sticky sessions or externalized state (Redis).

**CAP (preview):** Distributed systems trade Consistency, Availability, Partition tolerance. Partition happens → choose C or A. Deep dive Week 4.

**Common probes:**
- "How do you handle hot keys?" → caching, sharding, read replicas.
- "Single region or multi-region?" → latency vs complexity.

---

## Saturday — DSA Deep Practice (4h)

| Time | Task |
|------|------|
| 15 min | Warm-up: `valid_palindrome` + `group_anagrams` from memory. |
| 50 min | **LC 75 Sort Colors** (Med, B75, NC). Dutch national flag — 3 pointers. |
| 50 min | **LC 238 Product of Array Except Self** (Med, B75, NC). Prefix/suffix without division. |
| 45 min | **LC 271 Encode and Decode Strings** (Med, B75, NC). Length-delimited encoding. |
| 40 min | **LC 560 Subarray Sum Equals K** (Med, NC). Prefix sum + hash freq. |
| 30 min | Re-attempt ★ problems you missed: 3Sum, Group Anagrams, Top K. |
| 10 min | Week retrospective: 3 weak patterns → TRACKER retrospective table. |

**Encode/Decode template:**

```python
from typing import List

def encode(strs: List[str]) -> str:
    parts = []
    for s in strs:
        parts.append(f"{len(s)}#{s}")
    return "".join(parts)

def decode(s: str) -> List[str]:
    out, i = [], 0
    while i < len(s):
        j = s.index("#", i)
        length = int(s[i:j])
        i = j + 1
        out.append(s[i:i + length])
        i += length
    return out

if __name__ == "__main__":
    data = ["neet", "code", "love", "you"]
    assert decode(encode(data)) == data
```

---

## Sunday — System Design: Load Balancing (4h)

| Time | Task |
|------|------|
| 90 min | Study summary + implement mental diagram. |
| 60 min | Compare 3 algorithms with example server weights. |
| 45 min | Write API sketch for health-check service (below). |
| 45 min | **35-min mock script** — run aloud with timer; record voice notes. |

### 1-Page Summary: Load Balancing

**Purpose:** Distribute traffic across N backends; improve availability, throughput, and fault isolation.

**Layers:**
- **L4 (transport):** TCP/UDP, IP + port. Fast, no HTTP awareness. (AWS NLB)
- **L7 (application):** HTTP path/host/header routing. SSL termination, WAF. (AWS ALB, NGINX)

**Algorithms:**

| Algorithm | Behavior | Best for |
|-----------|----------|----------|
| Round robin | Sequential rotation | Homogeneous servers |
| Weighted RR | Proportional to capacity | Mixed instance sizes |
| Least connections | Route to fewest active conns | Long-lived connections |
| Consistent hashing | Same key → same server | Caching, minimal resharding |

**Health checks:** Active (LB probes `/health`) vs passive (observe 5xx). Unhealthy instances drained; connection draining for in-flight requests (30–300s).

**Sticky sessions:** `session_id` cookie → same backend. Simplifies local cache; hurts failover. Prefer external session store.

**Capacity tie-in (from Saturday's API):**
- 7,000 peak RPS, 500 RPS/server → 14 servers
- Add LB pair (active/passive) — not in data path bottleneck if L7 handles ~100k RPS

### API Sketch — Health-Aware Router

```
POST /v1/route          # internal
  body: { "client_ip", "path", "session_id?" }
  returns: { "backend_id", "backend_host" }

GET  /health            # per backend
  returns: 200 { "status": "ok", "cpu": 0.42 }
```

### Mermaid — High-Level Flow

```mermaid
flowchart LR
    C[Clients] --> DNS[DNS / GeoDNS]
    DNS --> LB[L7 Load Balancer]
    LB --> A1[App 1]
    LB --> A2[App 2]
    LB --> A3[App N]
    A1 --> R[(Redis Session)]
    A2 --> R
    A3 --> R
    A1 --> DB[(Primary DB)]
    DB --> REP[(Read Replicas)]
```

### Deep Dives

1. **SSL termination at LB** — certs on LB; backend HTTP in VPC. Pros: central cert mgmt. Cons: encrypted hop inside VPC (often acceptable).
2. **Connection draining** — on deploy, mark instance unhealthy; wait drain period before kill.
3. **Global load balancing** — GeoDNS routes to nearest region; cross-region failover if health check fails.

### Failure Modes

| Failure | Mitigation |
|---------|------------|
| LB single point of failure | LB redundancy pair, Anycast IP |
| Thundering herd on cold cache | Request coalescing, warmup |
| Sticky session to dead node | Short TTL + health-based re-route |
| Uneven load (hot keys) | Consistent hashing + virtual nodes |

### 35-Minute Mock Script — Load Balancing Deep Dive

| Min | You say | Interviewer probe |
|-----|---------|-------------------|
| 0–3 | "I'll cover how we'd route 7k peak RPS across stateless app servers." | "Why L7 over L4?" |
| 3–8 | Draw client → LB → 3 apps → Redis. Explain stateless JWT vs session. | "When is sticky session OK?" |
| 8–15 | Compare round robin vs least connections for WebSocket chat. | "What about long-lived connections?" |
| 15–22 | Health checks: 5s interval, 2 failures → unhealthy, 30s drain. | "Deploy during traffic?" |
| 22–28 | Consistent hashing for cache nodes; virtual nodes prevent skew. | "Node added — how much cache lost?" |
| 28–35 | Failure: AZ outage → DNS failover to region B. Trade latency for availability. | "CAP tradeoff here?" |

Mark TRACKER: Load balancing → `attempted`.

---

## Week 1 Checklist

- [ ] 15 DSA problems attempted (TRACKER rows 1–15)
- [ ] ★ mastered: Two Sum II, 3Sum, Container, Group Anagrams, Top K, Longest Consecutive
- [ ] Scaling + Load balancing summaries in notebook
- [ ] 35-min LB mock completed once
- [ ] `notes/dsa/two_pointers.py` and hashing templates run clean

**Preview Week 2:** Sliding window, stacks, linked lists + caching, SQL vs NoSQL.
