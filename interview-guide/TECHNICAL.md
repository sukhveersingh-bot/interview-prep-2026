# Technical Interview Question Bank (Pass 1)

> SDE + AI Engineer tracks — 2025–2026 market calibration.
> Model answers are ~60–90 seconds spoken (~150–220 words).

## SECTION 1 — SDE Track
### 1a. Core CS (15)
### Q1. When would you choose a hash map over a balanced tree, and what are the trade-offs?

**Frequency:** [very common]

**Model answer:** I'd reach for a hash map when I need average O(1) lookups, inserts, and deletes on arbitrary keys — things like caching, deduplication, or building frequency counts. The trade-off is that I lose ordering and predictable worst-case behavior: hash collisions can degrade to O(n), and resizing the underlying array is expensive. A balanced tree like a red-black tree gives me O(log n) worst case with sorted iteration, which matters when I need range queries or stable ordering. In interviews I also mention load factor, good hash functions, and whether I can tolerate occasional rehash spikes in production.

**Go deeper:** Follow-ups usually cover open addressing vs chaining, why Java HashMap becomes a tree after too many collisions in one bucket, and how consistent hashing helps in distributed caches.
### Q2. Explain how a hash map works internally.

**Frequency:** [very common]

**Model answer:** Under the hood, a hash map stores key-value pairs in an array of buckets. I hash the key to an index, handle collisions — typically chaining with linked lists or trees, or open addressing with probing — and resize when load factor crosses a threshold, usually around 0.75. Get and put are O(1) average because buckets stay small if the hash spreads keys well. I watch for pitfalls: mutable keys whose hash changes after insertion, poor hash distribution causing hot buckets, and memory overhead from maintaining bucket arrays plus node objects.

**Go deeper:** They may ask about Java HashMap's treeification threshold, why prime bucket counts were historically used, or how ConcurrentHashMap reduces lock contention with segmented buckets.
### Q3. What's the time and space complexity of common operations on arrays, linked lists, and dynamic arrays?

**Frequency:** [very common]

**Model answer:** For a static array, index access is O(1), but insert/delete in the middle is O(n) because elements shift. A singly linked list gives O(1) insert/delete at a known node but O(n) search and no random access. A dynamic array — like Python list or Java ArrayList — amortizes append to O(1) via doubling capacity, though occasional resize is O(n). Space-wise, arrays are cache-friendly and compact; linked lists pay pointer overhead per node. I pick based on access patterns: random reads favor arrays; frequent middle inserts favor linked structures or tree-based alternatives.

**Go deeper:** Expect questions on amortized analysis of dynamic array doubling, cache locality effects, and when skip lists or deque structures are better choices.
### Q4. Compare stacks, queues, and deques — when do you use each?

**Frequency:** [common]

**Model answer:** A stack is LIFO — I use it for DFS, undo history, parsing with nested structures, and call stacks. A queue is FIFO — BFS, job schedulers, buffering work between producers and consumers. A deque gives O(1) operations at both ends, which is ideal for sliding-window problems, work-stealing schedulers, or implementing a queue with a circular buffer efficiently. In system design, queues decouple services and absorb traffic spikes; stacks model nested transactions or rollback semantics.

**Go deeper:** Interviewers often pivot to implementing a queue with two stacks, or discuss bounded vs unbounded queues and backpressure.
### Q5. How do B-trees and B+ trees differ, and why do databases use them for indexes?

**Frequency:** [very common]

**Model answer:** B-trees store keys and values in all nodes; B+ trees keep values only in leaf nodes and link leaves for sequential scans. Both stay balanced with high fanout, so tree height stays low — often three or four levels even for billions of rows. That minimizes disk I/O because each node maps to a page. I'd choose a B+ tree index when range queries and ordered scans matter, which is most OLTP and many analytics workloads. Hash indexes win for point lookups but can't do ranges.

**Go deeper:** Page splits, fill factor, covering indexes, and why SSDs changed but didn't eliminate the B+ tree advantage.
### Q6. Explain the difference between a process and a thread.

**Frequency:** [very common]

**Model answer:** A process is an isolated execution environment with its own virtual memory space, file descriptors, and OS bookkeeping. Threads within a process share that memory and resources but have separate stacks and registers. I'd use processes when I need fault isolation — a crash in one worker shouldn't take down others — and threads when I need low-latency shared-state concurrency, accepting that I must synchronize carefully. Context switching between processes is heavier than between threads because of address space separation.

**Go deeper:** Follow-ups cover copy-on-write in fork, the GIL in Python, and when green threads or async I/O is preferable to OS threads.
### Q7. What is a race condition, and how do you prevent it?

**Frequency:** [very common]

**Model answer:** A race condition happens when two or more threads access shared mutable state concurrently, at least one writes, and there's no synchronization — so the outcome depends on scheduling order. I prevent it with mutexes, read-write locks, atomic operations, or by design: immutable data, message passing, or confining mutable state to a single thread. In production I also use code review patterns, ThreadSanitizer in CI, and stress tests. The fix isn't always 'add a lock' — sometimes I restructure to eliminate shared mutable state entirely.

**Go deeper:** They may ask about deadlock conditions, lock ordering, compare-and-swap, or why double-checked locking is tricky in Java.
### Q8. Compare mutexes, semaphores, and read-write locks.

**Frequency:** [common]

**Model answer:** A mutex is mutual exclusion — one owner at a time, typically for protecting a critical section updating shared data. A semaphore generalizes that with a permit count: I use it to limit concurrency, like allowing N simultaneous DB connections or throttling API calls. A read-write lock lets many readers or one writer, which helps read-heavy caches where writes are rare. I'd avoid holding locks while doing I/O, keep critical sections small, and prefer higher-level constructs like concurrent queues when they fit.

**Go deeper:** Expect discussion of spinlocks vs blocking locks, priority inversion, and futex implementation on Linux.
### Q9. What happens in memory when you allocate on the stack versus the heap?

**Frequency:** [common]

**Model answer:** Stack allocation is tied to function call frames — it's fast, automatically reclaimed when the function returns, and cache-friendly, but limited in size and lifetime. Heap allocation via malloc or new survives beyond the calling function; the allocator manages free lists or arenas, which adds overhead and fragmentation risk. In languages with GC, heap objects are tracked for collection. I think about object lifetimes: short-lived locals on stack or inline; long-lived or dynamically sized objects on heap. Large stack allocations can overflow; heap leaks accumulate in long-running servers.

**Go deeper:** Follow-ups on memory pools, arena allocators, and how garbage collectors use generational hypothesis.
### Q10. Explain virtual memory and why it matters.

**Frequency:** [common]

**Model answer:** Virtual memory gives each process an isolated address space mapped by the MMU to physical RAM and swap. Pages that aren't resident trigger page faults; the OS can evict cold pages. This enables overcommit, ASLR for security, and copy-on-write after fork. For me as an engineer, it explains why random memory access patterns hurt — TLB misses and page faults — and why memory-mapped files are efficient for large read-mostly datasets. Container memory limits interact with cgroup OOM behavior in production.

**Go deeper:** They may ask about page tables, huge pages, and working set vs resident set size.
### Q11. OOP vs functional programming — when does each shine?

**Frequency:** [common]

**Model answer:** OOP models domain entities with encapsulation, inheritance, and polymorphism — great for large business domains with clear nouns and evolving hierarchies, like payment processors or UI component trees. Functional programming emphasizes immutable data, pure functions, and composition — excellent for data pipelines, parallel transforms, and reasoning about correctness because fewer side effects mean fewer bugs. In practice I mix both: immutable value objects with OOP boundaries, or FP inside services with OO at the API layer. The interview signal is whether I pick paradigms for maintainability, not ideology.

**Go deeper:** Follow-ups on composition vs inheritance, monads in practice, and how Rust blends ownership with OO patterns.
### Q12. What's a common Big-O trap candidates fall into in coding interviews?

**Frequency:** [very common]

**Model answer:** The classic trap is assuming hash map operations are always O(1) without accounting for worst case or hidden costs — like calling key in dict inside a loop when I could use a set, or sorting when a heap would suffice. Another is missing that string concatenation in a loop is O(n²) in many languages unless I use a StringBuilder or join. Nested loops aren't automatically O(n²) if inner work shrinks — analyze aggregate cost. I always state assumptions: input size, whether data fits in memory, and if I'm counting comparisons vs memory access.

**Go deeper:** They may give a code snippet and ask you to fix the complexity, or discuss Master theorem for divide-and-conquer.
### Q13. How would you detect a cycle in a linked list?

**Frequency:** [very common]

**Model answer:** I'd use Floyd's tortoise and hare: two pointers, one moves one step, the other two. If they meet, there's a cycle; if the fast pointer hits null, there isn't. That's O(n) time and O(1) space. Alternatively, I could track visited nodes in a hash set — simpler to explain but O(n) space. In interviews I mention why this matters beyond puzzles: cycle detection appears in dependency graphs, GC reachability, and deadlock detection in wait-for graphs.

**Go deeper:** Follow-up: find the cycle start node, or detect cycle in an directed graph with DFS coloring.
### Q14. Explain recursion vs iteration — stack overflow risks and when to convert.

**Frequency:** [common]

**Model answer:** Recursion expresses divide-and-conquer and tree traversals cleanly; each call adds a stack frame, so depth is bounded by stack size — typically thousands to millions of frames depending on platform. Iteration with an explicit stack simulates recursion with controlled memory. I'd convert deep recursion to iteration in production paths, or use tail recursion if the language optimizes it. Tail-call optimization isn't guaranteed in Python or Java, so I don't rely on it there.

**Go deeper:** They may ask for explicit-stack DFS implementation or trampoline pattern in functional languages.
### Q15. What is memoization and when is it appropriate?

**Frequency:** [common]

**Model answer:** Memoization caches results of expensive pure function calls keyed by arguments — turning exponential recursion, like naive Fibonacci, into polynomial time. It's appropriate when subproblems overlap and optimal substructure exists — classic DP. I use functools.lru_cache in Python or an explicit dict. Caveats: memory growth, cache key must capture all inputs that affect output, and not helpful if subproblems don't repeat. In distributed systems, memoization becomes caching with TTL and invalidation policies.

**Go deeper:** Follow-ups on bottom-up DP vs top-down memoization, and cache eviction policies in production.
### 1b. Python (10)
### Q16. What is the GIL and how does it affect concurrency in Python?

**Frequency:** [very common]

**Model answer:** The Global Interpreter Lock is a mutex in CPython that lets only one thread execute Python bytecode at a time in a single process. That means CPU-bound multithreading won't scale across cores — I use multiprocessing or native extensions instead. For I/O-bound work, threads still help because they release the GIL while waiting on network or disk. Asyncio avoids thread overhead for many concurrent I/O operations on one thread. In interviews I clarify this is CPython-specific; Jython and PyPy behave differently.

**Go deeper:** Follow-ups on multiprocessing start methods, why numpy releases the GIL during C loops, and subprocess vs threading for parallelism.
### Q17. Explain generators and iterators — why use yield?

**Frequency:** [very common]

**Model answer:** An iterator implements __iter__ and __next__; a generator is a lazy iterator created by a function with yield. I use generators to process large datasets without loading everything into memory — streaming logs, paginated API results, or pipeline stages. yield suspends state between calls, so local variables persist. Generator expressions mirror list comprehensions but lazy. They're also the foundation for async generators in modern Python.

**Go deeper:** They may ask to implement a generator-based flatten, or compare itertools to manual generators.
### Q18. How do decorators work, and give a practical example.

**Frequency:** [very common]

**Model answer:** Decorators are functions that wrap another function to extend behavior without modifying its source — syntactic sugar for func = decorator(func). Under the hood, the decorator receives the callable and returns a new callable, often using functools.wraps to preserve metadata. I use them for logging, timing, authentication checks, and retry logic. Class-based decorators can hold state. Understanding decorators means understanding closures and that decoration happens at import time.

**Go deeper:** Follow-up: write a parameterized decorator @retry(times=3), or explain descriptor protocol for @property.
### Q19. What are context managers and the with statement?

**Frequency:** [very common]

**Model answer:** Context managers guarantee setup and teardown via __enter__ and __exit__, even when exceptions occur — classic for files, locks, DB connections, and transactions. contextlib.contextmanager lets me write them with yield in a generator. I prefer with open(...) as f over manual close in finally blocks because it's harder to leak resources. In async code, async with handles the same pattern for aiohttp sessions and DB pools.

**Go deeper:** They may ask you to implement a context manager class or use ExitStack for dynamic resource management.
### Q20. When do you choose asyncio versus threading versus multiprocessing?

**Frequency:** [very common]

**Model answer:** I pick asyncio for many concurrent I/O-bound coroutines on one thread — web scrapers, API aggregators, chat servers — where await points are clear. Threading suits blocking I/O libraries that aren't async-native, or moderate parallelism with shared in-memory state. Multiprocessing bypasses the GIL for CPU-bound parallelism but pays process spawn cost and requires picklable data for IPC. Often I combine them: asyncio event loop with run_in_executor for blocking calls.

**Go deeper:** Follow-ups on event loop internals, TaskGroup in 3.11+, and ProcessPoolExecutor sizing.
### Q21. What are dataclasses and when do you use them over regular classes or dicts?

**Frequency:** [common]

**Model answer:** Dataclasses auto-generate __init__, __repr__, and comparison methods from annotated fields — less boilerplate than plain classes, more structure than dicts. I use them for DTOs, config objects, and intermediate pipeline records. field(default_factory=list) fixes the mutable default trap. For immutable records, frozen=True. When I need validation or serialization, I might layer Pydantic on top, but dataclasses are stdlib and lightweight.

**Go deeper:** Compare NamedTuple, TypedDict, and Pydantic BaseModel trade-offs.
### Q22. How do you use Python typing effectively in production code?

**Frequency:** [common]

**Model answer:** I annotate public APIs with concrete types — Optional, Union, generics like list[str] — so mypy or pyright catch bugs before runtime. TypedDict for structured dicts, Protocol for duck typing, and Literal for enums improve readability. I don't annotate every local variable; focus on boundaries: function signatures, class attributes, module exports. typing gets me IDE autocomplete and safer refactors. Runtime, annotations are mostly ignored unless using beartype or pydantic validation.

**Go deeper:** Follow-ups on variance (covariant lists), TypeGuard, and gradual typing trade-offs.
### Q23. Explain the mutable default argument gotcha.

**Frequency:** [very common]

**Model answer:** Default arguments are evaluated once at function definition time, not per call. So def append_item(x, lst=[]) shares one list across all calls — classic bug. I fix it with def append_item(x, lst=None): lst = lst if lst is not None else []. Same trap hits dataclass field(default=[]) — use default_factory. Once you know the rule, it's easy to spot in code review.

**Go deeper:** They may show broken code and ask you to fix it, or mention similar traps with class attributes.
### Q24. What is late binding in closures, and how do you avoid the loop variable trap?

**Frequency:** [very common]

**Model answer:** Closures capture variables by reference, not value. In for i in range(3): funcs.append(lambda: i), all lambdas see i equals 2. I fix it with default arg capture: lambda i=i: i, or functools.partial. This bites in decorators and callback registration too. Understanding late binding explains why closures plus mutables need careful testing.

**Go deeper:** Follow-up: explain nonlocal, or implement a once decorator correctly.
### Q25. How does Python memory management and garbage collection work?

**Frequency:** [common]

**Model answer:** CPython uses reference counting for immediate reclamation plus a generational cyclic GC for reference cycles — like two objects pointing at each other. When refcount hits zero, the object is freed. Cycles are collected periodically by scanning containers. I watch for __del__ methods interfering with GC, and use weakref for caches. Large objects may use pymalloc arenas. For performance-critical code, object churn matters — reuse buffers, use slots on classes to shrink footprint.

**Go deeper:** Follow-ups on gc module debugging, tracemalloc, and why circular refs leak in some C extensions.
### 1c. Web & APIs (10)
### Q26. REST vs GraphQL vs gRPC — when would you pick each?

**Frequency:** [very common]

**Model answer:** I choose REST for public HTTP APIs with cacheable resources, simple CRUD, and broad client support — it's the default for web and mobile backends. GraphQL when clients need flexible field selection and I want to avoid over-fetching across many views — good for product-heavy frontends, with cost control via query depth limits and persisted queries. gRPC for internal service-to-service calls needing strong contracts, low latency, streaming, and binary protobuf payloads — common in microservices meshes. I often expose REST or GraphQL externally and gRPC internally.

**Go deeper:** Follow-ups on protobuf evolution, GraphQL N+1 with DataLoader, and REST versioning strategies.
### Q27. What does idempotency mean for APIs, and how do you implement it?

**Frequency:** [very common]

**Model answer:** An idempotent operation produces the same result if applied once or multiple times — critical for retries after network failures. GET, PUT, DELETE should be idempotent; POST usually isn't unless I add an Idempotency-Key header stored with the response for 24 hours. Payment APIs are the textbook case: retrying a charge must not double-charge. I implement with unique request IDs, dedup tables, and status codes — 409 for conflict, 200 with same body on replay.

**Go deeper:** They may ask about exactly-once semantics vs at-least-once delivery in message queues.
### Q28. How do you design pagination for a large dataset API?

**Frequency:** [very common]

**Model answer:** For most APIs I start with cursor-based pagination — opaque cursor encoding sort key plus id — because it's stable under inserts and deletes unlike offset/limit, which degrades on deep pages. I return next_cursor, has_more, and optionally total_count if cheap to compute. Offset is fine for admin UIs with small page numbers. Keyset pagination on indexed columns avoids OFFSET scans. I document default page size, max limit, and sort order.

**Go deeper:** Follow-ups on encoding cursors securely, relay-style GraphQL connections, and export streaming.
### Q29. Explain authentication versus authorization.

**Frequency:** [very common]

**Model answer:** Authentication verifies identity — who you are — via passwords, OAuth, SSO, or API keys. Authorization decides permissions — what you can do — via RBAC, ABAC, or ACLs after identity is established. A valid JWT proves authN; checking roles or scopes on the endpoint is authZ. I never conflate them: 401 for failed authentication, 403 when authenticated but not permitted. In microservices, the gateway may authenticate; each service still authorizes.

**Go deeper:** Follow-ups on OAuth2 flows, OIDC vs SAML, and service-to-service mTLS.
### Q30. JWT vs session cookies — trade-offs?

**Frequency:** [very common]

**Model answer:** Session cookies store a session ID referencing server-side state — easy revocation, smaller cookie, but needs session store and sticky sessions or shared Redis. JWTs are self-contained, stateless, good for microservices and mobile — but revocation is hard without blocklists or short TTL plus refresh tokens. I use HttpOnly, Secure, SameSite cookies for browser sessions; JWTs for API-to-API with RS256 and key rotation. Never put secrets in JWT payloads — they're base64, not encrypted.

**Go deeper:** Follow-ups on refresh token rotation, JWT alg none attack, and session fixation.
### Q31. How does HTTP caching work?

**Frequency:** [common]

**Model answer:** Caches use Cache-Control directives — max-age, no-store, private — plus validators ETag and Last-Modified. A client sends If-None-Match; server returns 304 Not Modified if unchanged, saving bandwidth. I set CDN cache keys carefully for authenticated content, use stale-while-revalidate for resilience, and Vary on Accept-Encoding or Authorization when needed. For APIs, GET responses can cache; mutations invalidate via tags or short TTLs.

**Go deeper:** They may ask about CDN cache poisoning, heuristic freshness, and cache busting strategies.
### Q32. When would you use WebSockets versus HTTP long polling or SSE?

**Frequency:** [common]

**Model answer:** WebSockets give full-duplex persistent connections — best for chat, collaborative editing, gaming, or low-latency market data where both sides send frequently. Server-Sent Events are simpler one-way server push over HTTP — great for notifications and live feeds with automatic reconnect. Long polling is a fallback when WebSockets are blocked by corporate proxies. I add heartbeat pings, backpressure handling, and auth on connection upgrade for WebSockets.

**Go deeper:** Follow-ups on scaling WebSockets with Redis pub/sub, and HTTP/2 multiplexing vs WS.
### Q33. What makes an API design 'good' for external developers?

**Frequency:** [common]

**Model answer:** Consistent naming, predictable error shapes with machine-readable codes, versioning strategy documented upfront, idempotent writes, pagination defaults, rate limit headers, and OpenAPI specs that match behavior. I design for the unhappy path first — clear 4xx vs 5xx, retry guidance. Examples in docs beat abstract descriptions. Breaking changes get migration windows; additive changes are preferred.

**Go deeper:** They may ask you to critique a bad API or design endpoints for a resource.
### Q34. How do you handle rate limiting and abuse prevention?

**Frequency:** [common]

**Model answer:** I implement token bucket or sliding window limits per API key or IP, return 429 with Retry-After, and expose X-RateLimit-Remaining headers. Layer WAF rules, bot detection, and captcha on auth endpoints. For expensive operations, separate quotas from cheap reads. Distributed rate limits use Redis with atomic INCR and TTL. I monitor for threshold tuning — too tight hurts legit users; too loose enables abuse.

**Go deeper:** Follow-ups on leaky bucket vs token bucket, and global vs per-tenant limits in SaaS.
### Q35. Explain CORS and why it exists.

**Frequency:** [common]

**Model answer:** Same-origin policy blocks browsers from reading cross-origin responses to protect users' sessions on other sites. CORS lets servers opt in via Access-Control-Allow-Origin and related headers. Preflight OPTIONS requests happen for non-simple methods or custom headers. I configure explicit allowed origins — not * with credentials — and whitelist methods and headers. CORS is browser-only; server-to-server calls ignore it.

**Go deeper:** They may ask about CSRF vs CORS, or SameSite cookies as complementary protection.
### 1d. Databases (10)
### Q36. How do database indexes work internally?

**Frequency:** [very common]

**Model answer:** B-tree or B+ tree indexes map indexed column values to row locators — heap TID or primary key — so lookups avoid full table scans. Each node fits a disk page; fanout keeps height low. Writes update the index alongside the table, which costs insert latency. Composite indexes follow left-prefix rules. I choose columns with high selectivity and queries that filter or join on them. Too many indexes slow writes and confuse the optimizer.

**Go deeper:** Follow-ups on index-only scans, partial indexes, and when the optimizer ignores an index.
### Q37. Explain ACID and isolation levels — what anomalies does each prevent?

**Frequency:** [very common]

**Model answer:** ACID: Atomicity rolls back failed transactions, Consistency enforces constraints, Isolation hides concurrent transactions, Durability survives crashes via WAL. Isolation levels trade concurrency for anomalies: Read Uncommitted allows dirty reads; Read Committed prevents them; Repeatable Read stops non-repeatable reads; Serializable prevents phantoms — with performance cost. Postgres default RC is stronger than SQL standard RC. I pick the lowest level that preserves correctness for the workload.

**Go deeper:** They may ask about MVCC in Postgres, gap locks in MySQL, or SELECT FOR UPDATE use cases.
### Q38. What is the N+1 query problem and how do you fix it?

**Frequency:** [very common]

**Model answer:** N+1 happens when code loads N parent rows then fires one query per row for related data — 1 + N round trips. I fix it with JOIN FETCH or eager loading in ORMs, batch IN queries, or dataloaders in GraphQL. In SQL I use JOINs or lateral subqueries. Detection: ORM query logging, APM traces showing query explosion. Prevention: review access patterns in code review.

**Go deeper:** Follow-ups on select_related vs prefetch_related in Django, or dataloader batching semantics.
### Q39. SQL vs NoSQL — how do you choose?

**Frequency:** [very common]

**Model answer:** I choose SQL when I need strong consistency, complex joins, transactions, and a stable schema — most OLTP, billing, inventory. NoSQL — document, wide-column, graph — when I need horizontal scale on simple access patterns, flexible schema, or specialized models like time-series or graph traversals. Many systems use both: Postgres for source of truth, Elasticsearch for search, Redis for cache. The decision is access patterns and consistency requirements, not hype.

**Go deeper:** They may ask CAP theorem nuances, or when CockroachDB/Spanner blur the line.
### Q40. What is connection pooling and why does it matter?

**Frequency:** [common]

**Model answer:** Opening DB connections is expensive — TCP, auth, memory on the server. A pool maintains warm connections reused by app threads, with max size, idle timeout, and health checks. Without pooling, traffic spikes exhaust max_connections or add latency. I size pools per service instance so total connections stay within DB limits — often tens per pod, not thousands. PgBouncer adds transaction-level pooling for serverless.

**Go deeper:** Follow-ups on pool sizing formula, connection leaks, and prepared statement issues with pooling.
### Q41. How do you run database migrations safely at scale?

**Frequency:** [common]

**Model answer:** I make migrations backward compatible: expand — add nullable column — then deploy code, then contract — drop old column. Avoid long table locks: use online schema change tools like gh-ost or pg_repack for large tables. Batch backfills with checkpointing. Feature flags gate code reading new schema. I never combine destructive DDL with Friday deploys. Rollback plan is forward-fix migrations, not reversing DDL.

**Go deeper:** They may ask about blue/green schema versioning and dual-write periods.
### Q42. Explain normalization vs denormalization.

**Frequency:** [common]

**Model answer:** Normalization reduces redundancy — 3NF splits entities so updates don't cause anomalies. Denormalization duplicates data for read performance — fewer joins, faster dashboards. I normalize OLTP schemas; denormalize deliberately for read replicas, materialized views, or analytics with clear refresh strategy. Every denormalized field needs an invalidation or rebuild story.

**Go deeper:** Follow-ups on star schema for warehouses and slowly changing dimensions.
### Q43. What is a database transaction log and how does replication use it?

**Frequency:** [common]

**Model answer:** The WAL records changes before they're applied to data pages — enabling crash recovery and replication. Standby replicas replay the log for physical replication; logical decoding feeds CDC to Kafka or cross-version upgrades. I monitor replication lag — delayed secondaries cause stale reads and failover risk. Sync replication trades durability for latency.

**Go deeper:** They may ask about split-brain, quorum, and Patroni-style failover.
### Q44. How do you optimize a slow query?

**Frequency:** [very common]

**Model answer:** I EXPLAIN ANALYZE to see plan — seq scan vs index scan, join order, row estimates. Fix missing indexes, stale statistics with ANALYZE, rewrite correlated subqueries as joins, limit selected columns, paginate. Check for implicit casts preventing index use. At scale, partition pruning and read replicas help. I verify with before/after metrics, not just local dev.

**Go deeper:** Follow-ups on query planner hints, partial indexes, and covering indexes.
### Q45. Explain optimistic vs pessimistic locking.

**Frequency:** [common]

**Model answer:** Pessimistic locking — SELECT FOR UPDATE — holds a row lock during transaction, preventing concurrent writes; good for high-contention inventory decrements. Optimistic locking uses a version column: read version, update WHERE version = old; if zero rows updated, retry. Better for low contention and long-running business logic. I pick based on conflict rate and UX tolerance for retry.

**Go deeper:** They may ask about distributed locks with Redis Redlock caveats.
### 1e. Cloud & DevOps (15)
### Q46. Walk me through a typical three-tier web app on AWS.

**Frequency:** [very common]

**Model answer:** I'd put CloudFront plus WAF in front, ALB routing to ECS or EC2 autoscaling group in private subnets, RDS Multi-AZ for Postgres, ElastiCache Redis for sessions, S3 for static assets, Secrets Manager for credentials, and Route 53 for DNS. Outbound via NAT gateway. IAM roles per service — no long-lived keys on instances. CloudWatch for logs and metrics, SNS alarms on error rate and latency.

**Go deeper:** Follow-ups on multi-region DR, cost optimization with Reserved Instances, and VPC peering.
### Q47. EC2 vs Lambda vs ECS/Fargate — when do you use each?

**Frequency:** [very common]

**Model answer:** Lambda for event-driven, spiky, short workloads — S3 triggers, API Gateway backends — with cold start awareness. ECS Fargate for always-on containers without managing EC2 — microservices with steady traffic. EC2 when I need GPU, custom kernel, or lowest cost at sustained high utilization with Reserved Instances. I often mix: Lambda for glue, Fargate for APIs, EC2 for batch ML training.

**Go deeper:** They may ask about Lambda provisioned concurrency and ECS service connect.
### Q48. What AWS services would you use for a data pipeline?

**Frequency:** [common]

**Model answer:** Ingest via Kinesis or MSK, land raw data in S3, transform with Glue or EMR Spark, catalog in Glue Data Catalog, query with Athena, load warehouse in Redshift or Snowflake on AWS. Orchestrate with Step Functions or Airflow on MWAA. IAM and Lake Formation for access control. CloudWatch and data quality checks at each stage.

**Go deeper:** Follow-ups on exactly-once in Kafka, and Iceberg vs Hive tables.
### Q49. Containers vs VMs — key differences?

**Frequency:** [very common]

**Model answer:** VMs virtualize hardware with a full guest OS — strong isolation, heavier footprint, minutes to boot. Containers share the host kernel, package app plus dependencies — seconds to start, higher density. I use VMs for legacy or strict tenancy; containers for microservices on Kubernetes. Security: containers aren't lightweight VMs — kernel escapes matter; I scan images and run as non-root.

**Go deeper:** Follow-ups on cgroups/namespaces, and when to use Firecracker microVMs.
### Q50. Explain Kubernetes basics — pods, services, deployments.

**Frequency:** [very common]

**Model answer:** A Pod is the smallest deploy unit — one or more containers sharing network namespace. Deployments manage replica sets and rolling updates. Services provide stable ClusterIP or LoadBalancer DNS to pods whose IPs change. I define desired state in YAML; controllers reconcile. ConfigMaps and Secrets inject config. Ingress routes HTTP. Namespaces isolate environments.

**Go deeper:** They may ask about liveness vs readiness probes, HPA, and pod disruption budgets.
### Q51. How would you design a CI/CD pipeline?

**Frequency:** [very common]

**Model answer:** On PR: lint, unit tests, SAST, build container, scan image, deploy to ephemeral preview. On merge to main: integration tests, push to registry, deploy staging, smoke tests, manual or automated promote to prod with canary. Store pipelines as code — GitHub Actions, GitLab CI. Secrets from vault. Artifact immutability — same image promoted, not rebuilt. Rollback is redeploy previous tag.

**Go deeper:** Follow-ups on trunk-based vs GitFlow, and deployment gates.
### Q52. What is Infrastructure as Code, and why Terraform over click-ops?

**Frequency:** [common]

**Model answer:** IaC defines infrastructure in versioned, reviewable code — reproducible environments, drift detection, disaster recovery from git. Terraform's declarative HCL with plan/apply gives preview of changes and provider ecosystem. Click-ops doesn't scale, lacks audit trail, and causes snowflake servers. I modularize by environment, remote state in S3 with locking, and never commit secrets.

**Go deeper:** They may compare CloudFormation/CDK, Pulumi, and import vs manage existing resources.
### Q53. Blue/green vs canary deployments — trade-offs?

**Frequency:** [very common]

**Model answer:** Blue/green switches all traffic between two identical environments — fast rollback, but double capacity cost and big-bang switch risk if issues appear late. Canary routes a small percentage to new version, monitors error rate and latency, then ramps — catches production-only bugs with limited blast radius. I use canary for customer-facing APIs; blue/green for internal services or when infra allows instant swap.

**Go deeper:** Follow-ups on feature flags vs deployment strategies, and Istio traffic splitting.
### Q54. How do you approach monitoring and alerting?

**Frequency:** [very common]

**Model answer:** I instrument the four golden signals — latency, traffic, errors, saturation — with RED/USE methods. Metrics in Prometheus or CloudWatch, logs structured JSON, traces with OpenTelemetry. Alerts page humans only for actionable, user-impacting SLO breaches — not every CPU blip. Runbooks linked from alerts. Dashboards for debugging, not alert sources. Error budgets connect reliability to release velocity.

**Go deeper:** Follow-ups on SLO vs SLA, alert fatigue reduction, and cardinality explosion.
### Q55. Production is down — what's your first 30 minutes?

**Frequency:** [very common]

**Model answer:** First I confirm the incident — check status page, error budget burn, customer reports — and assign roles: incident commander, comms, investigator. Mitigate over root-cause: rollback recent deploy, scale up, disable bad feature flag, fail over read replica. Parallel: preserve evidence — logs, traces, deploy timeline. Communicate ETA to stakeholders every 15 minutes. Post-incident within 48 hours: timeline, root cause, corrective actions — blameless.

**Go deeper:** They may ask for a specific war story structure or how you'd debug elevated 5xx.
### Q56. Explain IAM best practices on AWS.

**Frequency:** [common]

**Model answer:** Least privilege IAM policies, roles not users for services, no access keys on EC2 — instance profiles. Separate accounts per environment with Organizations. Enable CloudTrail. Regular access reviews. Permission boundaries for delegated admin. Break-glass roles with MFA and logging. Infrastructure roles scoped to one service's needs.

**Go deeper:** Follow-ups on STS assume role chains and SCPs in Organizations.
### Q57. How does autoscaling work for a web service?

**Frequency:** [common]

**Model answer:** Target tracking on CPU, request count per target, or custom metrics like queue depth. Scale-out fast, scale-in slow with cooldown to avoid flapping. Pre-warm for known events. Combine with load balancer health checks so unhealthy instances drain. For Kubernetes, HPA plus cluster autoscaler. Load test to validate policies.

**Go deeper:** They may ask about predictive scaling and capacity reservations.
### Q58. S3 consistency, durability, and lifecycle — what should I know?

**Frequency:** [common]

**Model answer:** S3 offers 11 nines durability via replication across AZs; read-after-write consistency for new objects. Storage classes — Standard, IA, Glacier — trade cost for retrieval latency. Lifecycle rules transition or expire prefixes. Versioning protects against accidental deletes. Cross-region replication for DR. I use SSE-KMS for encryption and block public access at account level.

**Go deeper:** Follow-ups on strong read consistency for overwrites, and S3 Select.
### Q59. What is a service mesh and when is it worth it?

**Frequency:** [rising-2026]

**Model answer:** A mesh — Istio, Linkerd — sidecar proxies handle mTLS, retries, timeouts, traffic splitting, and observability uniformly across microservices without baking it into each app. Worth it at dozens of services with complex east-west traffic; overkill for a monolith or small cluster. Cost: latency overhead and operational complexity.

**Go deeper:** They may compare mesh vs library-based resilience in app code.
### Q60. How do secrets management and rotation work in production?

**Frequency:** [common]

**Model answer:** Secrets live in AWS Secrets Manager or HashiCorp Vault — never in git or env files in images. Apps fetch at startup or via sidecar injection with short TTL. Rotation lambdas update DB credentials and dual-write period. Audit every access. CI gets OIDC to AWS — no static AWS keys in GitHub.

**Go deeper:** Follow-ups on sealing secrets in GitOps and zero-trust networking.

## SECTION 2 — AI Engineer Track
### 2a. ML Fundamentals (15)
### Q1. Explain bias-variance tradeoff.

**Frequency:** [very common]

**Model answer:** Bias is error from overly simple models that underfit — high training error. Variance is error from models too sensitive to training noise — low training error but high test error. My goal is balance: enough capacity to capture signal without memorizing noise. I diagnose with learning curves — high bias needs more features or complex model; high variance needs more data, regularization, or simpler model. Ensemble methods often reduce variance.

**Go deeper:** Follow-ups on double descent and whether it changes classical intuition.
### Q2. How do you prevent overfitting?

**Frequency:** [very common]

**Model answer:** More data if possible, regularization — L1/L2, dropout in neural nets — early stopping on validation loss, cross-validation for hyperparameter tuning, simpler models, feature selection, and data augmentation for images/text. I also reduce leakage and monitor train vs validation gap. For trees, limit depth and min samples per leaf.

**Go deeper:** They may ask about dropout at inference time or Bayesian approaches.
### Q3. What is train/test leakage and how do you avoid it?

**Frequency:** [very common]

**Model answer:** Leakage is when information from the test set influences training — scaling on full dataset before split, target encoding without CV, duplicate near-duplicates across splits, or using future data in time series. I split first, fit preprocessors on train only, use time-based splits for temporal data, and group splits by user or entity to avoid same-user leakage. Leakage inflates offline metrics and kills production performance.

**Go deeper:** Follow-ups on nested CV and why random k-fold fails for grouped data.
### Q4. How do you handle class imbalance?

**Frequency:** [very common]

**Model answer:** Start with the right metric — PR-AUC, F1, balanced accuracy — not raw accuracy. Try class weights, focal loss, or resampling — SMOTE cautiously. Threshold tuning on validation set for business cost asymmetry. For rare events, anomaly detection framing may help. Always report baseline prevalence and calibration.

**Go deeper:** They may ask about stratified sampling and evaluation on temporal holdout.
### Q5. When do you use PR-AUC over ROC-AUC?

**Frequency:** [very common]

**Model answer:** ROC-AUC can look optimistic with heavy class imbalance because TN inflation flatters the curve. PR-AUC focuses on positive class precision-recall tradeoff — more informative when positives are rare, like fraud or disease screening. I report both with prevalence context. If negatives dominate, PR-AUC tells me whether the model finds positives reliably.

**Go deeper:** Follow-ups on average precision vs trapezoidal AUC and cost-sensitive thresholds.
### Q6. Explain cross-validation pitfalls.

**Frequency:** [common]

**Model answer:** Standard k-fold shuffles break temporal and grouped structure — I use TimeSeriesSplit or GroupKFold. Tuning on the same CV folds you report inflates metrics — hold out a final test set or use nested CV. Data leakage through preprocessing fit on all folds is common. Small datasets give high variance in CV scores. For LLM evals, CV is less standard — fixed benchmark suites instead.

**Go deeper:** They may ask about stratified k-fold and repeated CV for stability.
### Q7. What is model calibration and why does it matter?

**Frequency:** [common]

**Model answer:** Calibration means predicted probabilities match observed frequencies — if I predict 0.7, roughly 70% should be positive. miscalibrated models hurt decision thresholds and downstream ranking. I measure with reliability diagrams, Brier score, or ECE. Fix with Platt scaling, isotonic regression, or temperature scaling for neural nets. Important in finance, medicine, and any system using probability for actions.

**Go deeper:** Follow-ups on calibration vs discrimination and post-hoc vs train-time calibration.
### Q8. How do you assess feature importance?

**Frequency:** [common]

**Model answer:** For linear models, coefficients with scaled features. Tree models: gain-based importance — watch correlated features splitting importance. SHAP gives consistent local explanations. Permutation importance measures drop in metric when shuffling a feature — model-agnostic. I validate importance on holdout data; don't trust single-method rankings blindly.

**Go deeper:** They may ask about LIME limitations and causal vs predictive importance.
### Q9. Precision vs recall — how do you choose the tradeoff?

**Frequency:** [very common]

**Model answer:** It depends on error costs. High recall when missing a positive is costly — cancer screening, fraud. High precision when false alarms are costly — spam filters annoying users, expensive human review. I plot PR curve, pick threshold on validation set aligned with business KPI, and document who owns threshold changes in production.

**Go deeper:** Follow-ups on F-beta and multi-class extensions.
### Q10. What's the difference between L1 and L2 regularization?

**Frequency:** [common]

**Model answer:** L2 ridge penalizes squared weights — shrinks all features smoothly, handles multicollinearity. L1 lasso can zero out weights — implicit feature selection, sparse models. Elastic net combines both. In neural nets, weight decay is L2; L1 less common. Choice affects interpretability and generalization.

**Go deeper:** They may ask about dropout as implicit regularization.
### Q11. Explain Type I vs Type II errors in ML context.

**Frequency:** [common]

**Model answer:** Type I false positive — approving bad loan, flagging innocent user. Type II false negative — missing fraud, failing to diagnose. ML metrics map directly: precision relates to FP; recall relates to FN. Business defines which error is worse; I tune accordingly and quantify dollar cost if possible.

**Go deeper:** Follow-ups on statistical power and sample size planning.
### Q12. How do you detect and handle outliers?

**Frequency:** [common]

**Model answer:** EDA with IQR, z-scores, or domain rules first — outliers may be errors or important signal. Robust scalers, Huber loss, or tree models handle outliers better than linear regression. Removing outliers requires justification; cap or transform instead of delete when unsure. In production, monitor feature distributions for drift.

**Go deeper:** They may ask about isolation forest for anomaly detection.
### Q13. What is data drift vs concept drift?

**Frequency:** [very common]

**Model answer:** Data drift is change in input feature distribution P(X) — seasonality, new user demographics. Concept drift is change in P(Y|X) — fraud patterns evolve, policy changes labels. Detection: PSI, KS test on features; performance monitoring on labels when available. Retrain triggers differ: data drift may need feature recalibration; concept drift needs new labels and model update.

**Go deeper:** Follow-ups on MMD tests and windowed vs adaptive retraining.
### Q14. How do you design a train/validation/test split for a new project?

**Frequency:** [common]

**Model answer:** Hold out 15-20% test untouched until final evaluation. Validation for hyperparameter tuning and early stopping. Stratify on target for classification; time-based split for temporal data; group by entity for user-level tasks. Document split logic reproducibly with fixed seeds. Size validation for low variance in metric estimates.

**Go deeper:** They may ask about power analysis for test set size.
### Q15. Ensemble methods — bagging vs boosting intuition?

**Frequency:** [common]

**Model answer:** Bagging — random forest — trains diverse models on bootstrap samples and averages to reduce variance. Boosting — XGBoost, LightGBM — sequentially fits models correcting previous errors, reducing bias, but can overfit if not regularized. I use boosting for tabular competitions and production; bagging when parallel training and robustness matter.

**Go deeper:** Follow-ups on stacking and out-of-fold predictions to avoid leakage.
### 2b. Deep Learning (10)
### Q16. Explain backpropagation intuitively.

**Frequency:** [very common]

**Model answer:** Forward pass computes predictions and loss. Backprop applies chain rule from loss backward through the graph, computing gradients of each parameter. Optimizer steps weights to reduce loss. I think of it as assigning credit — how much each weight contributed to the error. Automatic differentiation frameworks build the computation graph and do this efficiently. Vanishing gradients in deep nets motivated ReLU, skip connections, and better init.

**Go deeper:** They may ask to derive gradient for a simple layer or explain computational graph.
### Q17. What causes vanishing and exploding gradients?

**Frequency:** [very common]

**Model answer:** Repeated multiplication of small derivatives in deep sigmoid/tanh networks shrinks gradients — early layers learn slowly. Exploding gradients blow up weights — RNNs on long sequences. Fixes: ReLU, batch norm, residual connections, gradient clipping, LSTM gates, proper initialization like Xavier/He. I monitor gradient norms during training.

**Go deeper:** Follow-ups on LSTM vs GRU and why transformers reduce path length.
### Q18. Batch normalization vs layer normalization — when each?

**Frequency:** [very common]

**Model answer:** Batch norm normalizes across batch dimension per channel — great for CNNs with large batches, acts as regularizer, sensitive to small batch sizes at inference. Layer norm normalizes across features per token — standard in transformers where batch and sequence vary; stable for NLP. Group norm helps small-batch vision. Pick based on architecture and batch constraints.

**Go deeper:** They may ask about running stats at inference for batch norm.
### Q19. CNN vs transformer inductive biases?

**Frequency:** [common]

**Model answer:** CNNs bake in locality and translation equivariance — excellent for images with limited data. Transformers are weaker inductive bias — need more data but model global relationships via attention — dominate NLP and increasingly vision at scale. Hybrid ConvNeXt and ViT tradeoffs exist. I match architecture to data size and structure.

**Go deeper:** Follow-ups on data efficiency and when to use hierarchical models.
### Q20. Fine-tuning vs feature extraction?

**Frequency:** [very common]

**Model answer:** Feature extraction freezes backbone, trains only head — fast, less data, less risk of catastrophic forgetting when data is small. Fine-tuning updates some or all layers — better when domain shift is large and you have enough labeled data. I often unfreeze top layers progressively — discriminative learning rates, lower LR for pretrained weights.

**Go deeper:** Follow-ups on LoRA as parameter-efficient fine-tuning.
### Q21. What are activation functions and why ReLU?

**Frequency:** [common]

**Model answer:** Activations introduce nonlinearity. ReLU — max(0,x) — avoids saturation on positive side, cheap, sparsifies activations. Downsides: dying ReLU. GELU/SwiGLU common in transformers. Sigmoid/tanh mostly in gates or output layers. Choice affects gradient flow and training stability.

**Go deeper:** They may ask about dead neurons and Leaky ReLU.
### Q22. How do you choose learning rate and batch size?

**Frequency:** [common]

**Model answer:** Start with LR finder or literature defaults — 1e-3 Adam baseline, scale with sqrt batch rule cautiously. Large batches need LR warmup and sometimes linear scaling. Small batches noisier but generalize differently. I use cosine decay, ReduceLROnPlateau, or OneCycle. Watch loss curve for divergence — LR too high — or plateau — too low.

**Go deeper:** Follow-ups on AdamW vs Adam and mixed precision training.
### Q23. Explain dropout and when you'd use it.

**Frequency:** [common]

**Model answer:** Dropout randomly zeros activations during training — ensemble effect, reduces co-adaptation. Typical 0.1-0.5 in FC layers; less in CNNs with batch norm. At inference, scale activations or use inverted dropout in training. Not always needed with large data and modern regularization.

**Go deeper:** They may ask about drop path in transformers.
### Q24. Transfer learning workflow for a custom vision task?

**Frequency:** [common]

**Model answer:** Start ImageNet pretrained ResNet or ViT, replace head for my classes, train head with frozen backbone, unfreeze top blocks with small LR, augment aggressively, early stop on val accuracy. Evaluate confusion matrix for class imbalance. Export ONNX if deploying to edge.

**Go deeper:** Follow-ups on domain adaptation when source and target differ.
### Q25. What is mixed precision training?

**Frequency:** [rising-2026]

**Model answer:** Use float16 or bfloat16 for forward/backward compute, float32 master weights for optimizer — faster on Tensor Cores, less memory, minimal accuracy loss with loss scaling. PyTorch autocast and GradScaler automate this. I enable on GPU training by default unless numerical instability appears.

**Go deeper:** They may ask about FP8 on H100 and quantization-aware training.
### 2c. LLMs & GenAI (20)
### Q26. Walk me through transformer architecture.

**Frequency:** [very common]

**Model answer:** Input tokens embed to vectors plus positional encoding. Stacked encoder blocks each have multi-head self-attention — each token attends to all tokens — plus feed-forward MLP, residual connections, and layer norm. Decoder adds masked self-attention and cross-attention to encoder for seq2seq. Output projection to vocab logits. Parallelizable training unlike RNNs. LLMs are mostly decoder-only stacks — GPT style.

**Go deeper:** Follow-ups on pre-norm vs post-norm, and rotary positional embeddings.
### Q27. What is the time complexity of self-attention?

**Frequency:** [very common]

**Model answer:** Standard attention is O(n²) in sequence length n for the attention matrix plus O(n) linear layers. Memory also O(n²) for full attention maps — bottleneck for long context. Mitigations: sparse attention, sliding window, linear attention approximations, FlashAttention IO optimization, and KV caching at inference.

**Go deeper:** They may ask to write scaled dot-product attention formula.
### Q28. Explain KV cache in LLM inference.

**Frequency:** [very common]

**Model answer:** During autoregressive generation, past key and value projections are cached so each new token only computes Q,K,V for itself but attends to cached K,V — avoids recomputing full sequence every step. Memory grows linearly with context times layers times heads. Quantizing KV cache and paging — PagedAttention — reduce GPU memory pressure.

**Go deeper:** Follow-ups on multi-query and grouped-query attention reducing cache size.
### Q29. What is quantization — GPTQ and AWQ at a high level?

**Frequency:** [very common]

**Model answer:** Quantization reduces weight and activation precision — FP16, INT8, INT4 — for faster inference and smaller models. GPTQ is post-training weight quantization with calibration data minimizing layer output error. AWQ protects salient weights identified by activation awareness. Both enable running 70B-class models on consumer GPUs with acceptable quality drop.

**Go deeper:** They may compare QAT vs PTQ and bitsandbytes NF4.
### Q30. LoRA and QLoRA — how do they work?

**Frequency:** [very common]

**Model answer:** LoRA freezes base weights and adds low-rank adapters — W plus BA — trained for downstream tasks with far fewer parameters. QLoRA quantizes base model to 4-bit, trains LoRA in float — fine-tune large models on one GPU. I pick rank r based on task complexity; merge adapters at deploy or serve dynamically.

**Go deeper:** Follow-ups on DoRA, adapter merging, and full fine-tune when LoRA isn't enough.
### Q31. RAG vs fine-tuning — how do you decide?

**Frequency:** [very common]

**Model answer:** RAG when knowledge changes frequently, needs citations, or I lack fine-tune data — retrieves docs at query time into context. Fine-tuning when I need style, format, or task-specific behavior baked in, or proprietary workflow patterns. Often both: RAG for facts, fine-tune for tone and tool use. Evaluate on held-out questions with grounding metrics.

**Go deeper:** They may ask about hybrid search and reranking in RAG pipelines.
### Q32. What chunking strategies work best for RAG?

**Frequency:** [very common]

**Model answer:** Balance context size and semantic coherence — 256-512 tokens with overlap 10-20% common starting point. Semantic chunking splits on embeddings similarity; structure-aware splits on headings in markdown or HTML. Smaller chunks improve retrieval precision; larger preserve context. I tune with recall@k on eval set and measure answer faithfulness.

**Go deeper:** Follow-ups on parent-document retrieval and contextual chunk headers.
### Q33. How do you choose an embedding model?

**Frequency:** [common]

**Model answer:** Match domain — general text vs code vs multilingual. Benchmark on my retrieval task with MTEB-style metrics — nDCG, recall@k. Consider dimension size vs latency, max sequence length, and hosting cost. Open models — bge, e5, voyage — vs API embeddings. Re-embed corpus if switching models.

**Go deeper:** They may ask about bi-encoder vs cross-encoder rerankers.
### Q34. How do you mitigate hallucinations in LLM apps?

**Frequency:** [very common]

**Model answer:** Ground with RAG and require citations, lower temperature for factual tasks, structured outputs with schema validation, confidence abstention when retrieval score low, fine-tune on refusal behavior, and human review for high-stakes. Eval hallucination rate on domain QA sets. Never trust LLM arithmetic without tools.

**Go deeper:** Follow-ups on faithfulness metrics and citation verification.
### Q35. How do you evaluate LLM applications?

**Frequency:** [very common]

**Model answer:** Combine automated benchmarks — exact match, BLEU where appropriate, LLM-as-judge with rubric — and human eval on sample. Track retrieval metrics separately from generation. Regression suite on every prompt/model change. Production: user thumbs, escalation rate, task completion. Avoid single numeric score — multidimensional dashboard.

**Go deeper:** They may ask about LLM-as-judge bias and inter-rater agreement.
### Q36. What are pitfalls of LLM-as-judge?

**Frequency:** [rising-2026]

**Model answer:** Position bias, leniency, self-preference if same model family, inconsistency across runs. Mitigate with swap order, multiple judges, human calibration set, and prefer deterministic checks when possible — regex, JSON schema, unit tests on tool outputs. Use judge for fuzzy quality, not sole gate.

**Go deeper:** Follow-ups on G-Eval and pairwise vs pointwise scoring.
### Q37. Explain agents and tool calling.

**Frequency:** [very common]

**Model answer:** An agent loops: LLM plans, selects tools — search, SQL, code exec — observes results, continues until done. Function calling schemas define parameters; model emits structured calls parsed by runtime. Reliability challenges: wrong tool choice, argument errors, infinite loops. I constrain with max steps, validation, and human approval for destructive actions.

**Go deeper:** They may ask about ReAct vs plan-and-execute patterns.
### Q38. What is MCP and why does it matter in 2026?

**Frequency:** [rising-2026]

**Model answer:** Model Context Protocol standardizes how LLM apps discover and invoke tools, read resources, and maintain context across hosts — USB-C for AI integrations. Instead of bespoke plugins per product, MCP servers expose capabilities consistently. Matters for composable agent stacks and security boundaries between model and data sources.

**Go deeper:** Follow-ups on MCP vs LangChain tools and auth for MCP servers.
### Q39. Prompt injection and guardrails — your approach?

**Frequency:** [very common]

**Model answer:** Treat user input and retrieved docs as untrusted — separate system and user channels, instruction hierarchy, output filtering for PII and policy violations. Guardrails: NeMo, Llama Guard, regex, semantic filters. Minimize privileged tool access. Monitor jailbreak attempts. No perfect defense — depth in layers and blast radius limits.

**Go deeper:** Follow-ups on indirect injection via RAG documents.
### Q40. How do you optimize LLM inference cost?

**Frequency:** [very common]

**Model answer:** Right-size model — smaller model plus RAG beats huge model always. Quantization, batch requests, KV cache paging, prompt caching for repeated prefixes, truncate context intelligently, cache embeddings, use streaming for UX not cost. Track cost per successful task, not per token alone. Autoscale GPU pools; consider serverless vs dedicated.

**Go deeper:** They may ask about speculative decoding and continuous batching.
### Q41. Explain speculative decoding.

**Frequency:** [rising-2026]

**Model answer:** A small draft model generates k tokens quickly; large target model verifies them in parallel. Accepted tokens advance cheaply; rejection rewinds. Increases throughput without quality loss if draft aligns well. Used in production inference engines — vLLM, TensorRT-LLM.

**Go deeper:** Follow-ups on draft model selection and acceptance rate tuning.
### Q42. Continuous batching vs static batching?

**Frequency:** [rising-2026]

**Model answer:** Static batch waits until N requests fill — bad latency under variable load. Continuous batching — iteration-level scheduling — adds/removes sequences each forward pass as requests arrive and finish. Core to high GPU utilization in vLLM. Improves throughput and tail latency for serving.

**Go deeper:** They may ask about max batch tokens limits and preemption.
### Q43. How do you design prompts for production reliability?

**Frequency:** [common]

**Model answer:** Version prompts in git, few-shot examples curated not random, explicit output format JSON schema, chain-of-thought only when needed — costs tokens, eval every change on regression set. Separate prompts per task rather than one mega prompt. Log prompt hash with responses for debugging.

**Go deeper:** Follow-ups on DSPy-style automatic prompt optimization.
### Q44. Fine-tuning LLMs — full vs LoRA vs RLHF overview?

**Frequency:** [common]

**Model answer:** SFT on demonstration data teaches format and tasks. RLHF/DPO aligns preferences — helpful, harmless. Full fine-tune expensive; LoRA/QLoRA default for most enterprise tasks. RLHF needs reward model and human prefs — DPO simplifies offline preference learning. I start SFT plus eval before alignment complexity.

**Go deeper:** They may ask when DPO fails and need online RL.
### Q45. Context window limits — how do you handle long documents?

**Frequency:** [common]

**Model answer:** Chunk and RAG, hierarchical summarization, map-reduce over sections, or models with 128k+ context when budget allows. Long context isn't free — lost-in-the-middle phenomenon — so retrieval still helps. Compress history with rolling summaries for chat.

**Go deeper:** Follow-ups on needle-in-haystack evals and position encoding extrapolation.
### 2d. MLOps (15)
### Q46. What belongs in a model registry?

**Frequency:** [very common]

**Model answer:** Versioned artifacts — weights, metrics, hyperparameters, training data hash, code commit, environment spec, stage — staging/production/archived — and approval workflow. MLflow, W&B, SageMaker Model Registry. Enables reproducibility, rollback, and audit. Link registry entry to deployment manifest.

**Go deeper:** They may ask about immutable artifacts vs mutable metadata.
### Q47. How do you detect data drift in production?

**Frequency:** [very common]

**Model answer:** Monitor feature distributions vs training baseline — PSI, KS, Jensen-Shannon. Alert on thresholds; slice by segment. Unlabeled drift uses input stats; label drift uses delayed outcome metrics. Automate dashboards; tie alerts to retrain playbook. Shadow scoring new model on live traffic compares predictions.

**Go deeper:** Follow-ups on multivariate drift and Kolmogorov-Smirnov vs PSI.
### Q48. Shadow deployment vs A/B test for models?

**Frequency:** [common]

**Model answer:** Shadow runs new model in parallel without affecting users — compare predictions and latency safely. A/B routes fraction of traffic to new model for business metric impact — conversion, revenue. Shadow first for safety; A/B when ready to measure user-facing KPIs with statistical power.

**Go deeper:** They may ask about multi-armed bandits vs fixed split.
### Q49. What is a feature store and when do you need one?

**Frequency:** [common]

**Model answer:** Centralized offline — training batch features — and online — low-latency serving — feature definitions with point-in-time correctness. Needed when many models share features, train-serve skew is painful, and teams duplicate pipeline logic. Feast, Tecton, SageMaker Feature Store. Overkill for one model MVP.

**Go deeper:** Follow-ups on point-in-time joins and materialization latency.
### Q50. How do you ensure ML reproducibility?

**Frequency:** [very common]

**Model answer:** Pin data versions, seed everything, log git SHA, Docker image, library versions, and hyperparameters. Deterministic ops where possible on GPU. Experiment tracking stores artifacts. CI runs training smoke test on subset. Document data lineage from raw to features.

**Go deeper:** They may ask about non-determinism in CUDA and acceptable variance.
### Q51. A/B testing ML models — statistical considerations?

**Frequency:** [common]

**Model answer:** Define primary metric and MDE upfront, power analysis for sample size, randomize at user level to avoid interference, run long enough for weekly seasonality, sequential testing or fixed horizon to avoid peeking bias. Guardrail metrics — latency, error rate. Analyze intent-to-treat population.

**Go deeper:** Follow-ups on Simpson's paradox in sliced metrics and CUPED variance reduction.
### Q52. Monitoring LLM apps in production — what do you track?

**Frequency:** [very common]

**Model answer:** Latency P50/P99, tokens in/out, cost per request, error rate, retrieval hit rate, grounding/faithfulness scores on sample, user feedback, safety filter triggers, prompt injection attempts, model version. Log prompts and responses with PII redaction for debug. Alert on quality regression vs baseline eval.

**Go deeper:** They may ask about online eval sampling rate and human review queues.
### Q53. GPU capacity planning basics?

**Frequency:** [rising-2026]

**Model answer:** Estimate tokens/sec or images/sec per model config, multiply by peak QPS, add headroom for batching efficiency. Memory: model weights plus KV cache plus activations. Profile on target hardware. Mix GPU types — A100 for training, L4 for inference. Autoscale with queue depth; watch cold start for serverless GPU.

**Go deeper:** Follow-ups on model parallelism vs tensor parallelism for large models.
### Q54. CI/CD for ML — how differs from software CI/CD?

**Frequency:** [common]

**Model answer:** Besides unit tests, run data validation, training on subset, eval gate vs baseline, model card generation, integration test for serving container. Promote artifact not just code. Longer pipelines — async training jobs. Feature schema contracts tested in CI.

**Go deeper:** They may ask about git-lfs for large artifacts vs external registry.
### Q55. Concept drift response playbook?

**Frequency:** [common]

**Model answer:** Detect via performance drop on labeled slice or proxy metrics. Confirm not data pipeline bug. Short-term: adjust threshold, rules fallback. Medium: trigger retrain on recent window. Long: label collection campaign, architecture change. Postmortem whether drift was sudden or gradual.

**Go deeper:** Follow-ups on active learning to prioritize labeling.
### Q56. Batch vs online inference — trade-offs?

**Frequency:** [common]

**Model answer:** Batch: high throughput, scheduled jobs, cheaper GPU utilization — recommendations overnight. Online: real-time low latency — fraud scoring. Some systems hybrid: nearline features updated hourly, online scoring reads cache. Choose based on SLA and freshness requirements.

**Go deeper:** They may ask about streaming inference with Kafka.
### Q57. How do you handle PII in ML pipelines?

**Frequency:** [common]

**Model answer:** Minimize collection, tokenize or hash identifiers, differential privacy for aggregates, encrypt at rest and transit, access controls, retention limits. Training on redacted text; separate environments for prod data. Compliance review before using customer data for fine-tuning.

**Go deeper:** Follow-ups on GDPR right to deletion and model unlearning limits.
### Q58. Model rollback strategy?

**Frequency:** [common]

**Model answer:** Keep previous registry version hot-swappable, blue/green serving endpoints, feature flags for model routing. Automated rollback if error rate or latency SLO breaches in canary. Same input schema contract enforced — breaking changes need parallel endpoint.

**Go deeper:** They may ask about dual-model ensembles during transition.
### Q59. Feature store train-serve skew — causes and fixes?

**Frequency:** [common]

**Model answer:** Different code paths, timing — training uses batch aggregates computed differently than streaming —, library version mismatch. Fix: unified feature definitions, point-in-time correct joins, integration tests comparing offline vs online feature values on same entity snapshot.

**Go deeper:** Follow-ups on streaming features with Flink and materialization lag.
### Q60. Cost monitoring for ML platforms?

**Frequency:** [rising-2026]

**Model answer:** Tag resources by team, project, experiment. Track GPU-hours, storage for datasets, embedding API spend. Budget alerts, idle resource cleanup, spot instances for training. Showback/chargeback drives efficient model choice.

**Go deeper:** They may ask about FinOps for SageMaker and unused EBS volumes.

---

## SECTION 3 — Quick-Reference Cheat Sheets

### Cheat Sheet 1: Big-O Complexity Table

| Structure / Operation | Average | Worst | Notes |
|----------------------|---------|-------|-------|
| Array access | O(1) | O(1) | Cache-friendly |
| Array insert (middle) | O(n) | O(n) | Shift elements |
| Dynamic array append | O(1)* | O(n) | *Amortized |
| Linked list search | O(n) | O(n) | No random access |
| Hash map get/put | O(1) | O(n) | Worst: collisions |
| Balanced BST search | O(log n) | O(log n) | Ordered traversal |
| Heap insert/extract | O(log n) | O(log n) | Priority queue |
| Merge sort | O(n log n) | O(n log n) | Stable |
| Quick sort | O(n log n) | O(n²) | In-place average |
| BFS/DFS graph | O(V+E) | O(V+E) | Adjacency list |
| Binary search | O(log n) | O(log n) | Sorted input |
| Dijkstra | O(E log V) | O(E log V) | Non-negative weights |

**Common traps:** Hidden O(n) in `key in list`; string concat in loop; nested loops with shrinking inner range ≠ always O(n²).

---

### Cheat Sheet 2: SQL Joins

```
INNER JOIN     — only matching rows in BOTH tables
LEFT JOIN      — ALL rows from left + matches from right (NULL if no match)
RIGHT JOIN     — ALL rows from right + matches from left
FULL OUTER     — all rows from both; NULL where no match
CROSS JOIN     — Cartesian product (every combo)

Example:
  SELECT u.name, o.total
  FROM users u
  LEFT JOIN orders o ON u.id = o.user_id
  -- keeps users with zero orders (o.total IS NULL)
```

**When to use:** INNER for required relationships; LEFT for "all A optionally B"; EXISTS often faster than COUNT subquery for semi-join logic.

---

### Cheat Sheet 3: HTTP Status Codes

| Code | Meaning | When |
|------|---------|------|
| 200 | OK | Success with body |
| 201 | Created | POST created resource |
| 204 | No Content | Success, empty body |
| 301 | Moved Permanently | URL changed forever |
| 304 | Not Modified | Cached; use local copy |
| 400 | Bad Request | Client syntax/validation error |
| 401 | Unauthorized | Auth failed (who are you?) |
| 403 | Forbidden | Auth OK but not allowed |
| 404 | Not Found | Resource doesn't exist |
| 409 | Conflict | Duplicate, state conflict |
| 422 | Unprocessable | Semantic validation failed |
| 429 | Too Many Requests | Rate limited |
| 500 | Internal Server Error | Server bug |
| 502 | Bad Gateway | Upstream invalid response |
| 503 | Service Unavailable | Overload/maintenance |
| 504 | Gateway Timeout | Upstream too slow |

**Interview tip:** 401 vs 403 distinction is asked constantly. 5xx = your problem; 4xx = client's (usually).

---

### Cheat Sheet 4: AWS Service-to-Use-Case Map

| Use Case | Primary Services |
|----------|------------------|
| Static website / CDN | S3 + CloudFront |
| REST API | API Gateway + Lambda or ALB + ECS |
| Long-running containers | ECS/EKS on EC2 or Fargate |
| Relational DB | RDS (Postgres/MySQL), Aurora |
| NoSQL KV | DynamoDB |
| Cache | ElastiCache (Redis/Memcached) |
| Message queue | SQS |
| Pub/sub streaming | SNS, Kinesis, MSK (Kafka) |
| Batch / ETL | Glue, EMR, Step Functions |
| Object storage / data lake | S3 + Athena + Glue Catalog |
| Secrets | Secrets Manager, Parameter Store |
| Auth users | Cognito |
| DNS | Route 53 |
| CI/CD | CodePipeline, CodeBuild (or GitHub Actions + OIDC) |
| Monitoring | CloudWatch, X-Ray, OpenSearch |
| IaC | CloudFormation, CDK, Terraform |
| ML training | SageMaker, EC2 GPU |
| ML serving | SageMaker endpoints, ECS + TorchServe |

---

### Cheat Sheet 5: Transformer Block (ASCII)

```
Input Tokens → [Token Embedding + Positional Encoding]
                        │
                        ▼
        ┌───────────────────────────────────┐
        │  ENCODER BLOCK (×N layers)        │
        │  ┌─────────────────────────────┐  │
        │  │ Multi-Head Self-Attention   │  │
        │  │  Q,K,V = Linear(x)          │  │
        │  │  Attention = softmax(QK^T/√d)V│ │
        │  └──────────────┬──────────────┘  │
        │                 + (residual)       │
        │                 ▼ LayerNorm        │
        │  ┌─────────────────────────────┐  │
        │  │ Feed-Forward (MLP)          │  │
        │  │  Linear → GELU → Linear     │  │
        │  └──────────────┬──────────────┘  │
        │                 + (residual)       │
        │                 ▼ LayerNorm        │
        └───────────────────────────────────┘
                        │
     DECODER adds: Masked Self-Attn + Cross-Attn to Encoder
                        │
                        ▼
              Linear → Softmax → Next Token

LLM (GPT): Decoder-only stack, causal mask on attention.
Inference: KV cache stores past K,V per layer for O(1) per token gen step.
```

---

### Cheat Sheet 6: ML Metric Selection Flowchart

```
START: What type of problem?
│
├─ REGRESSION
│   ├─ Outliers matter? → MAE (robust) vs MSE (penalizes large errors)
│   └─ Need interpretable % error? → MAPE (watch zero targets)
│
├─ CLASSIFICATION (balanced classes)
│   ├─ Need probability quality? → Brier score / Calibration (ECE)
│   └─ Ranking quality? → ROC-AUC
│
├─ CLASSIFICATION (IMBALANCED / rare positive)
│   ├─ Care about finding all positives? → Recall
│   ├─ Care about false alarms? → Precision
│   └─ Overall ranking? → PR-AUC (preferred over ROC-AUC)
│
├─ MULTI-CLASS
│   └─ Macro vs micro avg? → Macro: equal per class; Micro: global counts
│
├─ RANKING / RECOMMENDATION
│   └─ nDCG, MAP, MRR @ k
│
├─ NLP / LLM GENERATION
│   ├─ Exact match tasks? → EM / F1 token
│   ├─ Open-ended quality? → Human eval + LLM-as-judge (with caution)
│   └─ RAG? → Retrieval recall@k + answer faithfulness / groundedness
│
└─ Always: tie metric to BUSINESS cost (FP vs FN $) and report baseline!
```

---

---

## Document Stats

| Section | Questions |
|---------|-----------|
| SDE Track | 60 |
| AI Engineer Track | 60 |
| **Total Q&A** | **120** |
| Cheat Sheets | 6 |

*Generated for interview prep Pass 1. Pass 2 covers behavioral content in BEHAVIORAL.md.*
