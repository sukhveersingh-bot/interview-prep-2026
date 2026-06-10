# Week 8 — 1-D DP · RAG Pipeline at Scale

**DSA:** 1-D dynamic programming  
**System Design:** RAG pipeline at scale (AI Engineer)  
**Spaced repetition:** 5 from Weeks 5–6

---

## Monday — DP Foundations + Spaced Rep (≤2h)

| Time | Task |
|------|------|
| 50 min | **Spaced rep:** Number of Islands, Course Schedule, Word Search II, Median Finder, Validate BST. |
| 25 min | **LC 70 Climbing Stairs** (Easy, B75, NC). |
| 40 min | **LC 198 House Robber** (Med, B75, NC, ★). |

---

## Tuesday — Classic 1-D DP (≤2h)

| Time | Task |
|------|------|
| 40 min | **LC 213 House Robber II** (Med, B75, NC). Circular → two passes. |
| 40 min | **LC 322 Coin Change** (Med, B75, NC, ★). Unbounded knapsack. |
| 35 min | **LC 746 Min Cost Climbing Stairs** (Easy, B75, NC). |

---

## Wednesday — Subsequence DP (≤2h)

| Time | Task |
|------|------|
| 45 min | **LC 300 Longest Increasing Subsequence** (Med, B75, NC, ★). O(n log n) patience sort. |
| 45 min | **LC 139 Word Break** (Med, B75, NC). |
| 25 min | **LC 91 Decode Ways** (Med, B75, NC). |

```python
def length_of_lis(nums):
    import bisect
    tails = []
    for x in nums:
        i = bisect.bisect_left(tails, x)
        if i == len(tails):
            tails.append(x)
        else:
            tails[i] = x
    return len(tails)
```

---

## Thursday — More 1-D DP (≤2h)

| Time | Task |
|------|------|
| 40 min | **LC 152 Maximum Product Subarray** (Med, B75, NC). Track min and max. |
| 40 min | **LC 416 Partition Equal Subset Sum** (Med, B75, NC). 0/1 knapsack. |
| 35 min | **LC 5 Longest Palindromic Substring** (Med, B75, NC). Expand or DP. |

---

## Friday — RAG Fundamentals Study (≤2h)

| Time | Task |
|------|------|
| 90 min | Read ingestion + retrieval concepts (chunking, embeddings, hybrid search). |
| 20 min | Sketch data flow diagram on paper. |
| 10 min | List 10 clarifying questions for RAG design interviews. |

---

## Saturday — DP Marathon (4h)

| Time | Task |
|------|------|
| 60 min | Cold: House Robber, Coin Change, LIS. |
| 45 min | **LC 647 Palindromic Substrings** (Med, NC). |
| 45 min | **LC 377 Combination Sum IV** (Med, NC). |
| 45 min | DP pattern map: linear, knapsack, subsequence — 1 page. |
| 25 min | Retro. |

---

## Sunday — System Design: RAG Pipeline at Scale (4h)

### Requirements Clarification

| Type | Detail |
|------|--------|
| Functional | Ingest docs (PDF/HTML), chunk, embed, retrieve, generate answers with citations |
| Non-functional | 10M documents, 100k queries/day, p95 latency <3s, freshness <1h |
| AI-specific | Hallucination control, eval pipeline, model versioning |

### Capacity Estimation

- 10M docs × 20 chunks/doc × 1.5 KB/chunk ≈ **300 GB** raw text
- Embeddings: 10M × 20 × 768 dim × 4 B ≈ **600 GB** vectors
- Query: 100k/day ≈ 1.2 RPS avg, peak **15 RPS** (LLM-bound not retrieval)
- GPU: 1× A10 for 7B model batching ~50 tok/s → 2–3 replicas for peak

### API Design

```
POST /v1/ingest
  { "source_url", "collection_id", "metadata" }

POST /v1/query
  { "question", "collection_id", "top_k": 8, "model": "gpt-4o-mini" }
  → { "answer", "citations": [{ "chunk_id", "score", "snippet" }] }

POST /v1/eval/run
  { "dataset_id", "metrics": ["faithfulness", "recall@5"] }
```

### Data Model

```
documents: doc_id, source, s3_uri, ingested_at, collection_id
chunks: chunk_id, doc_id, text, token_count, embedding_id
embeddings: vector DB (Pinecone/Weaviate/pgvector) — id, vector, metadata
query_log: query_id, question, retrieved_ids, answer, latency_ms, feedback
```

### Mermaid

```mermaid
flowchart TB
    IN[Ingest API] --> S3[(S3 Raw Docs)]
    IN --> W[Chunker Worker]
    W --> E[Embedding Service]
    E --> VDB[(Vector DB)]
    W --> META[(Postgres Metadata)]

    Q[Query API] --> R[Retriever]
    R --> VDB
    R --> BM25[OpenSearch BM25]
    R --> RR[Reranker]
    RR --> LLM[LLM Gateway]
    LLM --> Q
    Q --> LOG[Eval / Logging]
```

### Deep Dives

1. **Chunking strategy** — 512 tokens, 64 overlap; semantic chunking for code/docs.
2. **Hybrid retrieval** — BM25 ∪ vector → cross-encoder rerank top-50 → top-8 to LLM.
3. **Freshness** — CDC on source systems → incremental re-embed; versioned collections.

### Failure Modes

| Failure | Mitigation |
|---------|------------|
| Stale embeddings | TTL + webhook re-ingest |
| Retrieval miss | Query expansion, HyDE |
| LLM timeout | Fallback smaller model; cache frequent Q&A |
| Hallucination | Grounding prompt + citation-required + eval gate |

### 35-Min Mock Script

| Min | You | Probe |
|-----|-----|-------|
| 0–5 | Scope: enterprise KB, 10M docs, citations required | "Multi-tenant?" |
| 5–12 | Ingest: S3 → chunk → embed → vector DB; capacity math | "PDF tables?" |
| 12–20 | Query: hybrid retrieval + rerank + LLM context window budget | "100k QPD cost?" |
| 20–28 | Eval: golden set, recall@k, faithfulness LLM-judge | "Prevent hallucination?" |
| 28–35 | Failure: vector DB slow → cache hot collections; model rollback | "Real-time ingest?" |

---

## Week 8 Checklist

- [ ] 1-D DP problems 81–90
- [ ] ★ House Robber, Coin Change, LIS
- [ ] RAG design mock complete
