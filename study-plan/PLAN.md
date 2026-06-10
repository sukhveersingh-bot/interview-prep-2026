# 12-Week DSA + System Design Interview Prep Plan

**Profile:** Working SWE (Python), ~2h weekdays / ~4h weekends  
**Goal:** Interview-ready for SDE-2 and AI/ML Engineer roles  
**Split:** 60% DSA · 40% System Design

---

## Table of Contents

1. [How to Use This Plan](#how-to-use-this-plan)
2. [Weekly Skeleton](#weekly-skeleton)
3. [DSA Curriculum (Topic Sequence)](#dsa-curriculum-topic-sequence)
4. [System Design Curriculum](#system-design-curriculum)
5. [Spaced Repetition & Mock Protocol](#spaced-repetition--mock-protocol)
6. [File Index](#file-index)
7. [Minimum Viable Prep (4-Week Compressed)](#minimum-viable-prep-4-week-compressed)

---

## How to Use This Plan

### Daily workflow

1. Open `weeks/week-XX.md` for the current week.
2. Follow time-boxed blocks **in order** — do not skip the write-up block at the end of each DSA day.
3. After each problem, fill one line in `TRACKER.md` (status: `todo` → `attempted` → `mastered`).
4. **Weekend Day 1:** heavier DSA practice. **Weekend Day 2:** system design deep dive or mock.
5. End each week: 15-min retrospective — list 3 weak patterns, 1 SD concept to revisit.

### Time budget (enforced)

| Day type | Total cap | Typical split |
|----------|-----------|---------------|
| Weekday  | ≤ 2 h     | 70–80 min DSA, 40–50 min SD or write-up |
| Weekend  | ~ 4 h     | 2.5 h DSA, 1.5 h SD |

### Problem-solving protocol (every DSA problem)

1. **5 min** — restate constraints, brute force, target complexity.
2. **25–35 min** — implement in Python without autocomplete hints.
3. **10 min** — trace 2 edge cases on paper.
4. **10 min** — write complexity + 2 follow-up answers in your notebook.

### "Mastered" definition

- Solve cold in ≤25 min with correct Big-O and no hints.
- Explain approach aloud in <3 min.
- Handle at least one follow-up variant.

### Tools

- [LeetCode](https://leetcode.com) (primary)
- [NeetCode.io](https://neetcode.io) (pattern videos)
- Local Python 3.11+ for templates below
- Excalidraw or Mermaid Live for SD diagrams

---

## Weekly Skeleton

| Week | DSA Focus | System Design Focus | File |
|------|-----------|---------------------|------|
| 1 | Arrays, strings, two pointers, hashing | Scaling basics, load balancing | [week-01.md](weeks/week-01.md) |
| 2 | Sliding window, stacks/queues, linked lists | Caching, SQL vs NoSQL | [week-02.md](weeks/week-02.md) |
| 3 | Binary search + variants | Sharding/replication · URL shortener | [week-03.md](weeks/week-03.md) |
| 4 | Trees, BST, traversals | Consistency models · Rate limiter | [week-04.md](weeks/week-04.md) |
| 5 | Heaps, priority queues | Queues/streaming · News feed | [week-05.md](weeks/week-05.md) |
| 6 | Graphs: BFS/DFS/topo/union-find | CDNs, idempotency · Chat (WhatsApp) | [week-06.md](weeks/week-06.md) |
| 7 | Backtracking, tries | Observability · Notification system | [week-07.md](weeks/week-07.md) |
| 8 | 1-D DP | RAG pipeline at scale | [week-08.md](weeks/week-08.md) |
| 9 | 2-D DP, greedy | LLM inference serving platform | [week-09.md](weeks/week-09.md) |
| 10 | Intervals, monotonic stack + mocks | Feature store · Uber dispatch | [week-10.md](weeks/week-10.md) |
| 11 | Bit manipulation, prefix sums + mocks | Recommendation system e2e | [week-11.md](weeks/week-11.md) |
| 12 | Full review, weak-area drilling + mocks | ML training pipeline · Payment system | [week-12.md](weeks/week-12.md) |

---

## DSA Curriculum (Topic Sequence)

Topics appear in dependency order. Each week file contains day-level assignments; this section holds **pattern templates** and **problem banks**.

### 1. Arrays, Strings & Two Pointers (Week 1)

**Core idea:** Use index pairs (or fast/slow) to scan sorted or paired data in O(n) without extra space.

```python
from typing import List

def two_sum_sorted(nums: List[int], target: int) -> List[int]:
    left, right = 0, len(nums) - 1
    while left < right:
        s = nums[left] + nums[right]
        if s == target:
            return [left + 1, right + 1]
        if s < target:
            left += 1
        else:
            right -= 1
    return []

def remove_duplicates_inplace(nums: List[int]) -> int:
    if not nums:
        return 0
    write = 1
    for read in range(1, len(nums)):
        if nums[read] != nums[read - 1]:
            nums[write] = nums[read]
            write += 1
    return write

if __name__ == "__main__":
    assert two_sum_sorted([2, 7, 11, 15], 9) == [1, 2]
    a = [1, 1, 2, 2, 3]
    assert remove_duplicates_inplace(a) == 3 and a[:3] == [1, 2, 3]
```

| Problem | Difficulty | B75 | NC150 | Must-master |
|---------|------------|-----|-------|-------------|
| Two Sum | Easy | ✓ | ✓ | |
| Valid Palindrome | Easy | ✓ | ✓ | |
| Two Sum II | Med | ✓ | ✓ | ✓ |
| 3Sum | Med | ✓ | ✓ | ✓ |
| Container With Most Water | Med | ✓ | ✓ | ✓ |
| Trapping Rain Water | Hard | ✓ | ✓ | |
| Move Zeroes | Easy | | ✓ | |
| Sort Colors | Med | ✓ | ✓ | |
| Longest Substring Without Repeating (preview) | Med | ✓ | ✓ | |
| Valid Anagram | Easy | ✓ | ✓ | |
| Group Anagrams | Med | ✓ | ✓ | |
| Product of Array Except Self | Med | ✓ | ✓ | |

**Follow-ups:** What if array unsorted? (hash map). 3Sum → kSum generalization. Dutch flag → partition variants.

---

### 2. Hashing (Week 1)

```python
from collections import Counter, defaultdict
from typing import List, Dict

def group_anagrams(strs: List[str]) -> List[List[str]]:
    buckets: Dict[tuple, List[str]] = defaultdict(list)
    for s in strs:
        key = tuple(sorted(s))
        buckets[key].append(s)
    return list(buckets.values())

def subarray_sum_equals_k(nums: List[int], k: int) -> int:
    count = 0
    prefix = 0
    freq = defaultdict(int)
    freq[0] = 1
    for x in nums:
        prefix += x
        count += freq[prefix - k]
        freq[prefix] += 1
    return count

if __name__ == "__main__":
    assert len(group_anagrams(["eat", "tea", "tan", "ate", "nat", "bat"])) == 3
    assert subarray_sum_equals_k([1, 1, 1], 2) == 2
```

| Problem | Difficulty | B75 | NC150 | Must-master |
|---------|------------|-----|-------|-------------|
| Contains Duplicate | Easy | ✓ | ✓ | |
| Valid Anagram | Easy | ✓ | ✓ | |
| Group Anagrams | Med | ✓ | ✓ | ✓ |
| Top K Frequent Elements | Med | ✓ | ✓ | ✓ |
| Longest Consecutive Sequence | Med | ✓ | ✓ | ✓ |
| Subarray Sum Equals K | Med | | ✓ | |
| Encode and Decode Strings | Med | ✓ | ✓ | |
| Ransom Note | Easy | | ✓ | |
| Isomorphic Strings | Easy | | ✓ | |
| Happy Number | Easy | | ✓ | |
| First Missing Positive | Hard | | ✓ | |
| LRU Cache (preview) | Med | ✓ | ✓ | |

**Follow-ups:** Collision handling in real hash maps. When to use `Counter` vs `set`. Prefix-sum + hash for subarray problems.

---

### 3. Sliding Window (Week 2)

```python
from collections import Counter

def length_of_longest_substring(s: str) -> int:
    last = {}
    left = best = 0
    for right, ch in enumerate(s):
        if ch in last and last[ch] >= left:
            left = last[ch] + 1
        last[ch] = right
        best = max(best, right - left + 1)
    return best

def min_window_substring(s: str, t: str) -> str:
    need = Counter(t)
    missing = len(t)
    left = start = best_len = 0
    for right, ch in enumerate(s, 1):
        if need[ch] > 0:
            missing -= 1
        need[ch] -= 1
        while missing == 0:
            if best_len == 0 or right - left < best_len:
                start, best_len = left, right - left
            need[s[left]] += 1
            if need[s[left]] > 0:
                missing += 1
            left += 1
    return s[start:start + best_len] if best_len else ""

if __name__ == "__main__":
    assert length_of_longest_substring("abcabcbb") == 3
    assert min_window_substring("ADOBECODEBANC", "ABC") == "BANC"
```

| Problem | Difficulty | B75 | NC150 | Must-master |
|---------|------------|-----|-------|-------------|
| Best Time to Buy/Sell Stock | Easy | ✓ | ✓ | |
| Longest Substring Without Repeating | Med | ✓ | ✓ | ✓ |
| Longest Repeating Character Replacement | Med | ✓ | ✓ | |
| Permutation in String | Med | ✓ | ✓ | |
| Minimum Window Substring | Hard | ✓ | ✓ | ✓ |
| Sliding Window Maximum | Hard | ✓ | ✓ | |
| Max Consecutive Ones III | Med | | ✓ | |
| Fruit Into Baskets | Med | | ✓ | |
| Subarray Product Less Than K | Med | | ✓ | |
| Minimum Size Subarray Sum | Med | ✓ | ✓ | |
| Find All Anagrams in a String | Med | | ✓ | |
| Longest Ones After Flip | Med | | ✓ | |

**Follow-ups:** Fixed vs variable window. At-most-K vs exactly-K tricks (atMost(k) - atMost(k-1)).

---

### 4. Stacks & Queues (Week 2)

```python
from typing import List

def daily_temperatures(temps: List[int]) -> List[int]:
    stack: List[int] = []
    ans = [0] * len(temps)
    for i, t in enumerate(temps):
        while stack and temps[stack[-1]] < t:
            j = stack.pop()
            ans[j] = i - j
        stack.append(i)
    return ans

class MyQueue:
    def __init__(self):
        self.in_stack: List[int] = []
        self.out_stack: List[int] = []

    def push(self, x: int) -> None:
        self.in_stack.append(x)

    def pop(self) -> int:
        self._shift()
        return self.out_stack.pop()

    def peek(self) -> int:
        self._shift()
        return self.out_stack[-1]

    def _shift(self) -> None:
        if not self.out_stack:
            while self.in_stack:
                self.out_stack.append(self.in_stack.pop())

if __name__ == "__main__":
    assert daily_temperatures([73, 74, 75, 71, 69, 72, 76, 73]) == [1, 1, 4, 2, 1, 1, 0, 0]
    q = MyQueue()
    q.push(1)
    q.push(2)
    assert q.peek() == 1 and q.pop() == 1
```

| Problem | Difficulty | B75 | NC150 | Must-master |
|---------|------------|-----|-------|-------------|
| Valid Parentheses | Easy | ✓ | ✓ | ✓ |
| Min Stack | Med | ✓ | ✓ | |
| Evaluate RPN | Med | ✓ | ✓ | |
| Generate Parentheses | Med | ✓ | ✓ | |
| Daily Temperatures | Med | ✓ | ✓ | ✓ |
| Car Fleet | Med | ✓ | ✓ | |
| Largest Rectangle in Histogram | Hard | ✓ | ✓ | |
| Sliding Window Maximum | Hard | ✓ | ✓ | |
| Implement Queue using Stacks | Easy | | ✓ | |
| Decode String | Med | ✓ | ✓ | |
| Asteroid Collision | Med | | ✓ | |
| Remove K Digits | Med | | ✓ | |

---

### 5. Linked Lists (Week 2)

```python
from typing import Optional

class ListNode:
    def __init__(self, val: int = 0, next: Optional["ListNode"] = None):
        self.val = val
        self.next = next

def reverse_list(head: Optional[ListNode]) -> Optional[ListNode]:
    prev = None
    cur = head
    while cur:
        nxt = cur.next
        cur.next = prev
        prev = cur
        cur = nxt
    return prev

def has_cycle(head: Optional[ListNode]) -> bool:
    slow = fast = head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
        if slow is fast:
            return True
    return False

if __name__ == "__main__":
    a = ListNode(1, ListNode(2, ListNode(3)))
    r = reverse_list(a)
    assert r.val == 3 and r.next.val == 2
```

| Problem | Difficulty | B75 | NC150 | Must-master |
|---------|------------|-----|-------|-------------|
| Reverse Linked List | Easy | ✓ | ✓ | ✓ |
| Merge Two Sorted Lists | Easy | ✓ | ✓ | ✓ |
| Linked List Cycle | Easy | ✓ | ✓ | |
| Reorder List | Med | ✓ | ✓ | ✓ |
| Remove Nth Node From End | Med | ✓ | ✓ | |
| Copy List with Random Pointer | Med | ✓ | ✓ | |
| Add Two Numbers | Med | ✓ | ✓ | |
| Find Minimum in Rotated Sorted List | Med | ✓ | ✓ | |
| LRU Cache | Med | ✓ | ✓ | |
| Merge K Sorted Lists | Hard | ✓ | ✓ | |
| Reverse Nodes in k-Group | Hard | ✓ | ✓ | |
| Palindrome Linked List | Easy | | ✓ | |

---

### 6. Binary Search (Week 3)

```python
from typing import List

def binary_search(nums: List[int], target: int) -> int:
    lo, hi = 0, len(nums) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        if nums[mid] == target:
            return mid
        if nums[mid] < target:
            lo = mid + 1
        else:
            hi = mid - 1
    return -1

def lower_bound(nums: List[int], target: int) -> int:
    lo, hi = 0, len(nums)
    while lo < hi:
        mid = (lo + hi) // 2
        if nums[mid] < target:
            lo = mid + 1
        else:
            hi = mid
    return lo

if __name__ == "__main__":
    assert binary_search([1, 3, 5, 7], 5) == 2
    assert lower_bound([1, 3, 3, 5], 3) == 1
```

| Problem | Difficulty | B75 | NC150 | Must-master |
|---------|------------|-----|-------|-------------|
| Binary Search | Easy | ✓ | ✓ | |
| Search Insert Position | Easy | ✓ | ✓ | |
| Find Minimum in Rotated Sorted Array | Med | ✓ | ✓ | ✓ |
| Search in Rotated Sorted Array | Med | ✓ | ✓ | ✓ |
| Koko Eating Bananas | Med | ✓ | ✓ | |
| Find Peak Element | Med | | ✓ | |
| Median of Two Sorted Arrays | Hard | ✓ | ✓ | |
| Split Array Largest Sum | Hard | | ✓ | |
| Capacity To Ship Packages | Med | | ✓ | |
| Time Based Key-Value Store | Med | ✓ | ✓ | |
| Sqrt(x) | Easy | | ✓ | |
| Aggressive Cows | Hard | | ✓ | |

**Follow-ups:** `lower_bound` / `upper_bound` templates. BS on answer vs BS on index.

---

### 7. Trees & BST (Week 4)

```python
from collections import deque
from typing import Optional, List

class TreeNode:
    def __init__(self, val: int = 0, left: Optional["TreeNode"] = None, right: Optional["TreeNode"] = None):
        self.val = val
        self.left = left
        self.right = right

def level_order(root: Optional[TreeNode]) -> List[List[int]]:
    if not root:
        return []
    q = deque([root])
    out: List[List[int]] = []
    while q:
        level = []
        for _ in range(len(q)):
            node = q.popleft()
            level.append(node.val)
            if node.left:
                q.append(node.left)
            if node.right:
                q.append(node.right)
        out.append(level)
    return out

def is_valid_bst(root: Optional[TreeNode]) -> bool:
    def dfs(node: Optional[TreeNode], lo: float, hi: float) -> bool:
        if not node:
            return True
        if not (lo < node.val < hi):
            return False
        return dfs(node.left, lo, node.val) and dfs(node.right, node.val, hi)
    return dfs(root, float("-inf"), float("inf"))

if __name__ == "__main__":
    n = TreeNode(2, TreeNode(1), TreeNode(3))
    assert is_valid_bst(n)
    assert level_order(n) == [[2], [1, 3]]
```

| Problem | Difficulty | B75 | NC150 | Must-master |
|---------|------------|-----|-------|-------------|
| Invert Binary Tree | Easy | ✓ | ✓ | |
| Max Depth of Binary Tree | Easy | ✓ | ✓ | |
| Diameter of Binary Tree | Easy | ✓ | ✓ | |
| Balanced Binary Tree | Easy | ✓ | ✓ | |
| Lowest Common Ancestor of BST | Easy | ✓ | ✓ | ✓ |
| Binary Tree Level Order Traversal | Med | ✓ | ✓ | |
| Validate Binary Search Tree | Med | ✓ | ✓ | ✓ |
| Kth Smallest Element in BST | Med | ✓ | ✓ | |
| Construct BST from Preorder | Med | ✓ | ✓ | |
| Serialize and Deserialize Binary Tree | Hard | ✓ | ✓ | ✓ |
| Binary Tree Maximum Path Sum | Hard | ✓ | ✓ | |
| Word Search II (trie tie-in) | Hard | ✓ | ✓ | |

---

### 8. Heaps (Week 5)

```python
import heapq
from typing import List

def kth_largest(nums: List[int], k: int) -> int:
    heap: List[int] = []
    for x in nums:
        heapq.heappush(heap, x)
        if len(heap) > k:
            heapq.heappop(heap)
    return heap[0]

def merge_k_sorted(lists: List[List[int]]) -> List[int]:
    heap: List[tuple] = []
    for i, arr in enumerate(lists):
        if arr:
            heapq.heappush(heap, (arr[0], i, 0))
    out: List[int] = []
    while heap:
        val, li, idx = heapq.heappop(heap)
        out.append(val)
        if idx + 1 < len(lists[li]):
            heapq.heappush(heap, (lists[li][idx + 1], li, idx + 1))
    return out

if __name__ == "__main__":
    assert kth_largest([3, 2, 1, 5, 6, 4], 2) == 5
    assert merge_k_sorted([[1, 4], [2, 3]]) == [1, 2, 3, 4]
```

| Problem | Difficulty | B75 | NC150 | Must-master |
|---------|------------|-----|-------|-------------|
| Kth Largest Element in Array | Med | ✓ | ✓ | ✓ |
| Last Stone Weight | Easy | | ✓ | |
| K Closest Points to Origin | Med | ✓ | ✓ | |
| Kth Largest in Stream | Med | | ✓ | |
| Task Scheduler | Med | ✓ | ✓ | |
| Design Twitter | Med | ✓ | ✓ | |
| Find Median from Data Stream | Hard | ✓ | ✓ | ✓ |
| Merge k Sorted Lists | Hard | ✓ | ✓ | |
| Reorganize String | Med | | ✓ | |
| IPO | Hard | | ✓ | |
| Smallest Range Covering K Lists | Hard | | ✓ | |
| Top K Frequent Words | Med | | ✓ | |

---

### 9. Graphs (Week 6)

```python
from collections import deque, defaultdict
from typing import List, Dict

def bfs_shortest_path(graph: Dict[int, List[int]], start: int, goal: int) -> int:
    q = deque([(start, 0)])
    seen = {start}
    while q:
        node, dist = q.popleft()
        if node == goal:
            return dist
        for nei in graph[node]:
            if nei not in seen:
                seen.add(nei)
                q.append((nei, dist + 1))
    return -1

class UnionFind:
    def __init__(self, n: int):
        self.parent = list(range(n))
        self.rank = [0] * n

    def find(self, x: int) -> int:
        while self.parent[x] != x:
            self.parent[x] = self.parent[self.parent[x]]
            x = self.parent[x]
        return x

    def union(self, a: int, b: int) -> bool:
        ra, rb = self.find(a), self.find(b)
        if ra == rb:
            return False
        if self.rank[ra] < self.rank[rb]:
            ra, rb = rb, ra
        self.parent[rb] = ra
        if self.rank[ra] == self.rank[rb]:
            self.rank[ra] += 1
        return True

if __name__ == "__main__":
    g = {0: [1, 2], 1: [2], 2: [3], 3: []}
    assert bfs_shortest_path(g, 0, 3) == 2
    uf = UnionFind(4)
    uf.union(0, 1)
    assert uf.find(0) == uf.find(1)
```

| Problem | Difficulty | B75 | NC150 | Must-master |
|---------|------------|-----|-------|-------------|
| Number of Islands | Med | ✓ | ✓ | ✓ |
| Clone Graph | Med | ✓ | ✓ | |
| Pacific Atlantic Water Flow | Med | ✓ | ✓ | |
| Course Schedule | Med | ✓ | ✓ | ✓ |
| Course Schedule II | Med | ✓ | ✓ | |
| Redundant Connection | Med | | ✓ | |
| Word Ladder | Hard | ✓ | ✓ | |
| Network Delay Time | Med | ✓ | ✓ | |
| Cheapest Flights Within K Stops | Med | | ✓ | |
| Min Cost to Connect All Points | Med | ✓ | ✓ | |
| Graph Valid Tree | Med | | ✓ | |
| Alien Dictionary | Hard | | ✓ | |

---

### 10. Backtracking (Week 7)

```python
from typing import List

def subsets(nums: List[int]) -> List[List[int]]:
    res: List[List[int]] = []

    def dfs(i: int, path: List[int]) -> None:
        if i == len(nums):
            res.append(path[:])
            return
        dfs(i + 1, path)
        path.append(nums[i])
        dfs(i + 1, path)
        path.pop()

    dfs(0, [])
    return res

def permutations(nums: List[int]) -> List[List[int]]:
    res: List[List[int]] = []
    used = [False] * len(nums)

    def dfs(path: List[int]) -> None:
        if len(path) == len(nums):
            res.append(path[:])
            return
        for i, n in enumerate(nums):
            if used[i]:
                continue
            used[i] = True
            path.append(n)
            dfs(path)
            path.pop()
            used[i] = False

    dfs([])
    return res

if __name__ == "__main__":
    assert subsets([1, 2]) == [[], [2], [1], [1, 2]]
    assert len(permutations([1, 2, 3])) == 6
```

| Problem | Difficulty | B75 | NC150 | Must-master |
|---------|------------|-----|-------|-------------|
| Subsets | Med | ✓ | ✓ | ✓ |
| Combination Sum | Med | ✓ | ✓ | ✓ |
| Permutations | Med | ✓ | ✓ | |
| Subsets II | Med | ✓ | ✓ | |
| Combination Sum II | Med | ✓ | ✓ | |
| Word Search | Med | ✓ | ✓ | |
| Palindrome Partitioning | Med | ✓ | ✓ | |
| Letter Combinations of Phone | Med | ✓ | ✓ | |
| N-Queens | Hard | ✓ | ✓ | |
| Sudoku Solver | Hard | | ✓ | |
| Restore IP Addresses | Med | | ✓ | |
| Partition to K Equal Sum Subsets | Med | | ✓ | |

---

### 11. 1-D Dynamic Programming (Week 8)

```python
from typing import List

def climb_stairs(n: int) -> int:
    if n <= 2:
        return n
    a, b = 1, 2
    for _ in range(3, n + 1):
        a, b = b, a + b
    return b

def house_robber(nums: List[int]) -> int:
    prev2 = prev1 = 0
    for x in nums:
        prev2, prev1 = prev1, max(prev1, prev2 + x)
    return prev1

def coin_change(coins: List[int], amount: int) -> int:
    dp = [amount + 1] * (amount + 1)
    dp[0] = 0
    for a in range(1, amount + 1):
        for c in coins:
            if c <= a:
                dp[a] = min(dp[a], dp[a - c] + 1)
    return dp[amount] if dp[amount] <= amount else -1

if __name__ == "__main__":
    assert climb_stairs(5) == 8
    assert house_robber([2, 7, 9, 3, 1]) == 12
    assert coin_change([1, 2, 5], 11) == 3
```

| Problem | Difficulty | B75 | NC150 | Must-master |
|---------|------------|-----|-------|-------------|
| Climbing Stairs | Easy | ✓ | ✓ | |
| House Robber | Med | ✓ | ✓ | ✓ |
| House Robber II | Med | ✓ | ✓ | |
| Min Cost Climbing Stairs | Easy | ✓ | ✓ | |
| Coin Change | Med | ✓ | ✓ | ✓ |
| Longest Increasing Subsequence | Med | ✓ | ✓ | ✓ |
| Word Break | Med | ✓ | ✓ | |
| Decode Ways | Med | ✓ | ✓ | |
| Maximum Product Subarray | Med | ✓ | ✓ | |
| Partition Equal Subset Sum | Med | ✓ | ✓ | |
| Longest Palindromic Substring | Med | ✓ | ✓ | |
| Jump Game II | Med | | ✓ | |

---

### 12. 2-D DP & Greedy (Week 9)

```python
from typing import List

def unique_paths(m: int, n: int) -> int:
    row = [1] * n
    for _ in range(1, m):
        for j in range(1, n):
            row[j] += row[j - 1]
    return row[-1]

def min_path_sum(grid: List[List[int]]) -> int:
    m, n = len(grid), len(grid[0])
    dp = [float("inf")] * n
    dp[0] = 0
    for i in range(m):
        prev = float("inf")
        for j in range(n):
            prev = min(prev, dp[j]) + grid[i][j]
            dp[j] = prev
    return dp[-1]

def jump_game(nums: List[int]) -> bool:
    goal = len(nums) - 1
    for i in range(len(nums) - 1, -1, -1):
        if i + nums[i] >= goal:
            goal = i
    return goal == 0

if __name__ == "__main__":
    assert unique_paths(3, 4) == 3
    assert min_path_sum([[1, 3, 1], [1, 5, 1], [4, 2, 1]]) == 7
    assert jump_game([2, 3, 1, 1, 4])
```

| Problem (2-D DP) | Difficulty | B75 | NC150 | Must-master |
|------------------|------------|-----|-------|-------------|
| Unique Paths | Med | ✓ | ✓ | |
| Longest Common Subsequence | Med | ✓ | ✓ | ✓ |
| 0/1 Knapsack (classic) | Med | | ✓ | ✓ |
| Edit Distance | Med | ✓ | ✓ | ✓ |
| Interleaving String | Med | | ✓ | |
| Distinct Subsequences | Hard | | ✓ | |
| Burst Balloons | Hard | | ✓ | |
| Regular Expression Matching | Hard | ✓ | ✓ | |

| Problem (Greedy) | Difficulty | B75 | NC150 | Must-master |
|------------------|------------|-----|-------|-------------|
| Jump Game | Med | ✓ | ✓ | ✓ |
| Jump Game II | Med | | ✓ | |
| Gas Station | Med | ✓ | ✓ | |
| Hand of Straights | Med | | ✓ | |
| Merge Triplets | Med | | ✓ | |
| Partition Labels | Med | ✓ | ✓ | |
| Valid Parenthesis String | Med | | ✓ | |
| Candy | Hard | | ✓ | |

---

### 13. Intervals & Monotonic Stack (Week 10)

```python
from typing import List

def merge_intervals(intervals: List[List[int]]) -> List[List[int]]:
    intervals.sort(key=lambda x: x[0])
    merged: List[List[int]] = []
    for start, end in intervals:
        if not merged or start > merged[-1][1]:
            merged.append([start, end])
        else:
            merged[-1][1] = max(merged[-1][1], end)
    return merged

def daily_temperatures(temps: List[int]) -> List[int]:
    stack: List[int] = []
    ans = [0] * len(temps)
    for i, t in enumerate(temps):
        while stack and temps[stack[-1]] < t:
            j = stack.pop()
            ans[j] = i - j
        stack.append(i)
    return ans

if __name__ == "__main__":
    assert merge_intervals([[1, 3], [2, 6], [8, 10]]) == [[1, 6], [8, 10]]
```

| Problem (Intervals) | Difficulty | B75 | NC150 | Must-master |
|-------------------|------------|-----|-------|-------------|
| Insert Interval | Med | ✓ | ✓ | |
| Merge Intervals | Med | ✓ | ✓ | ✓ |
| Non-overlapping Intervals | Med | ✓ | ✓ | |
| Meeting Rooms | Easy | ✓ | ✓ | |
| Meeting Rooms II | Med | ✓ | ✓ | ✓ |
| Minimum Interval to Include Query | Hard | | ✓ | |
| Employee Free Time | Hard | | ✓ | |

| Problem (Monotonic Stack) | Difficulty | B75 | NC150 | Must-master |
|---------------------------|------------|-----|-------|-------------|
| Daily Temperatures | Med | ✓ | ✓ | ✓ |
| Largest Rectangle in Histogram | Hard | ✓ | ✓ | ✓ |
| Car Fleet | Med | ✓ | ✓ | |
| Sum of Subarray Minimums | Med | | ✓ | |
| Remove K Digits | Med | | ✓ | |

---

### 14. Bit Manipulation & Prefix Sums (Week 11)

```python
from typing import List

def single_number(nums: List[int]) -> int:
    x = 0
    for n in nums:
        x ^= n
    return x

def count_bits(n: int) -> List[int]:
    dp = [0] * (n + 1)
    for i in range(1, n + 1):
        dp[i] = dp[i >> 1] + (i & 1)
    return dp

def prefix_sum_range(nums: List[int], queries: List[List[int]]) -> List[int]:
    pref = [0]
    for x in nums:
        pref.append(pref[-1] + x)
    return [pref[r + 1] - pref[l] for l, r in queries]

if __name__ == "__main__":
    assert single_number([4, 1, 2, 1, 2]) == 4
    assert count_bits(5) == [0, 1, 1, 2, 1, 2]
    assert prefix_sum_range([1, 2, 3], [[0, 1], [1, 2]]) == [3, 5]
```

| Problem (Bits) | Difficulty | B75 | NC150 | Must-master |
|----------------|------------|-----|-------|-------------|
| Single Number | Easy | ✓ | ✓ | ✓ |
| Number of 1 Bits | Easy | ✓ | ✓ | |
| Counting Bits | Easy | ✓ | ✓ | |
| Reverse Bits | Easy | ✓ | ✓ | |
| Missing Number | Easy | ✓ | ✓ | |
| Sum of Two Integers | Med | ✓ | ✓ | |
| Reverse Integer | Med | | ✓ | |

| Problem (Prefix) | Difficulty | B75 | NC150 | Must-master |
|------------------|------------|-----|-------|-------------|
| Range Sum Query Immutable | Easy | | ✓ | |
| Subarray Sum Equals K | Med | | ✓ | ✓ |
| Product of Array Except Self | Med | ✓ | ✓ | |
| Contiguous Array | Med | | ✓ | |
| Maximum Size Subarray Sum Equals k | Med | | ✓ | |

---

### 15. Tries (Week 7)

```python
class TrieNode:
    def __init__(self):
        self.children = {}
        self.end = False

class Trie:
    def __init__(self):
        self.root = TrieNode()

    def insert(self, word: str) -> None:
        node = self.root
        for ch in word:
            node = node.children.setdefault(ch, TrieNode())
        node.end = True

    def search(self, word: str) -> bool:
        node = self.root
        for ch in word:
            if ch not in node.children:
                return False
            node = node.children[ch]
        return node.end

if __name__ == "__main__":
    t = Trie()
    t.insert("apple")
    assert t.search("apple") and not t.search("app")
```

| Problem | Difficulty | B75 | NC150 | Must-master |
|---------|------------|-----|-------|-------------|
| Implement Trie | Med | ✓ | ✓ | ✓ |
| Design Add and Search Words | Med | ✓ | ✓ | |
| Word Search II | Hard | ✓ | ✓ | ✓ |
| Replace Words | Med | | ✓ | |
| Map Sum Pairs | Med | | ✓ | |

---

## System Design Curriculum

### Fundamentals Track (Weeks 1–7)

Each session produces a **1-page summary** in your notebook. Week files contain the full write-ups.

| Week | Topic | Key questions to answer |
|------|-------|-------------------------|
| 1 | Scaling basics | Vertical vs horizontal; stateless services; CAP preview |
| 1 | Load balancing | L4 vs L7; algorithms; health checks; sticky sessions |
| 2 | Caching | Cache-aside, write-through; eviction; stampede |
| 2 | SQL vs NoSQL | When ACID wins; document/wide-column/graph tradeoffs |
| 3 | Sharding & replication | Hash vs range; leader-follower; quorum reads |
| 4 | Consistency models | Strong vs eventual; linearizability; PACELC |
| 5 | Queues & streaming | Kafka vs SQS; at-least-once; consumer groups |
| 6 | CDNs & idempotency | Edge caching; cache invalidation; idempotency keys |
| 7 | Observability | Metrics/logs/traces; SLIs/SLOs; alerting |

### Classic Designs (Weeks 3–7, 10)

| Week | Design | Deep dives |
|------|--------|------------|
| 3 | URL shortener | Base62 encoding, collision handling, analytics |
| 4 | Rate limiter | Token bucket vs sliding window, Redis atomicity |
| 5 | News feed | Fan-out on write vs read, ranking pipeline |
| 6 | Chat (WhatsApp) | WebSockets, presence, message ordering |
| 7 | Notification system | Multi-channel delivery, priority queues |
| 10 | Uber dispatch | Geospatial indexing, matching, surge pricing |

### AI-Engineer Designs (Weeks 8–12)

| Week | Design | Deep dives |
|------|--------|------------|
| 8 | RAG pipeline at scale | Chunking, embedding index, hybrid retrieval |
| 9 | LLM inference serving | Continuous batching, KV cache, GPU autoscaling |
| 10 | Feature store | Online/offline stores, point-in-time correctness |
| 11 | Recommendation system e2e | Two-tower model, real-time features, A/B infra |
| 12 | ML training pipeline | Experiment tracking, data versioning, orchestration |

Week 12 also covers **Payment system** (classic) and **distributed cache** (review).

Full requirements, APIs, capacity math, mermaid diagrams, failure modes, and 35-min mock scripts live in each week's Sunday (or designated SD) session.

---

## Spaced Repetition & Mock Protocol

### Spaced repetition (Weeks 3–12)

Every week includes **5 problems from ≥2 weeks ago**, timed cold:

1. Set 25-min timer per problem.
2. If stuck at 15 min, read hint only (pattern name), then finish.
3. Mark `mastered` only if solved cold with correct complexity.

**Rotation schedule:**

| Week | Rep problems sourced from |
|------|---------------------------|
| 3 | Week 1 |
| 4 | Week 1–2 |
| 5 | Week 2–3 |
| … | … |
| 12 | Weeks 8–10 weak areas |

### Timed DSA mocks (Weeks 10–12)

**Format:** 45 min · 2 problems (1 medium + 1 medium/hard) · voice-record yourself.

**Rubric (score each 1–4, target ≥14/16):**

| Criterion | 1 | 2 | 3 | 4 |
|-----------|---|---|---|---|
| Communication | Silent / confused | Some narration | Clear approach | Structured, checks understanding |
| Correctness | Wrong approach | Partial tests | Passes main cases | All cases + clean code |
| Complexity | Missing | Wrong | Correct final | Correct + tradeoff discussion |
| Edge cases | Ignored | Mentioned only | Handled most | Proactive + tests |

**Schedule:** 2 mocks/week — Wednesday evening + Saturday (see week-10/11/12 files).

---

## File Index

```
outputs/study-plan/
├── PLAN.md          ← you are here
├── TRACKER.md       ← week × topic checklist
└── weeks/
    ├── week-01.md … week-12.md
```

---

## Minimum Viable Prep (4-Week Compressed)

Use this if interviews land in **~4 weeks**. Same 60/40 split, ~18h/week.

### Week A — Foundations + URL Shortener

| Day | Block (≤2h weekday / 4h weekend) |
|-----|----------------------------------|
| Mon | Two pointers pattern + Two Sum II + Valid Palindrome |
| Tue | Hashing: Group Anagrams + Top K Frequent |
| Wed | Sliding window: Longest Substring + Min Window (start) |
| Thu | Stacks: Valid Parentheses + Daily Temperatures |
| Fri | **SD:** Scaling + load balancing summaries |
| Sat | **SD:** URL shortener full mock (35 min) + 3 DSA reviews |
| Sun | Linked list: Reverse + Merge Two Sorted; spaced rep 3 problems |

**Must-master by end:** 3Sum, Group Anagrams, Min Window Substring, Valid Parentheses, Reverse Linked List.

### Week B — Trees + Rate Limiter + Graphs Intro

| Day | Block |
|-----|-------|
| Mon | Binary search: Search Rotated Array + Koko Bananas |
| Tue | Trees: LCA BST + Validate BST |
| Wed | Trees: Level order + Serialize/Deserialize (skim) |
| Thu | Heaps: Kth Largest + Merge K Lists (outline) |
| Fri | **SD:** Caching + SQL vs NoSQL + consistency models |
| Sat | **SD:** Rate limiter mock + BFS Number of Islands |
| Sun | Course Schedule + Union Find; 5× spaced rep |

**Must-master:** Search Rotated Array, Validate BST, Number of Islands, Course Schedule.

### Week C — DP + News Feed + RAG

| Day | Block |
|-----|-------|
| Mon | 1-D DP: House Robber + Coin Change |
| Tue | 1-D DP: LIS + Word Break |
| Wed | 2-D DP: LCS + Edit Distance (pattern only) |
| Thu | Greedy: Jump Game + intervals Merge |
| Fri | **SD:** Queues/streaming + News feed design |
| Sat | **SD:** RAG pipeline at scale (AI role) |
| Sun | Backtracking: Subsets + Combination Sum; mock 45 min |

### Week D — Review + AI Serving + Payment

| Day | Block |
|-----|-------|
| Mon | Weak-area drill (your TRACKER gaps) |
| Tue | Intervals + monotonic stack: Merge Intervals + Daily Temps |
| Wed | Bits + prefix: Single Number + Subarray Sum Equals K |
| Thu | **SD:** LLM inference serving platform |
| Fri | **SD:** Payment system + feature store skim |
| Sat | **Full mock day:** 45 min DSA + 35 min SD back-to-back |
| Sun | **Full mock day:** repeat + behavioral stories |

### 4-week must-do problem set (35 problems)

Two Sum II, 3Sum, Group Anagrams, Top K Frequent, Longest Substring, Min Window, Valid Parentheses, Daily Temperatures, Reverse Linked List, Merge K Lists, Search Rotated Array, Validate BST, Kth Largest, Number of Islands, Course Schedule, House Robber, Coin Change, LIS, Merge Intervals, Subsets, Combination Sum, Product Except Self, LRU Cache, Word Break, Jump Game, plus 10 from your weakest TRACKER rows.

### 4-week SD checklist

- [ ] Scaling, LB, caching, DB choice, consistency (fundamentals)
- [ ] URL shortener (complete mock)
- [ ] Rate limiter (complete mock)
- [ ] News feed (outline + fan-out decision)
- [ ] RAG at scale OR LLM serving (pick per role)
- [ ] Payment system (idempotency + ledger)

**Success criteria:** 25+ problems at `mastered`, 4 SD designs deliverable in 35 min each, 2 recorded mocks scored ≥14/16.

---

*Generated for SDE + AI Engineer interview prep. Start with [week-01.md](weeks/week-01.md).*
