# Blind 75 — Graph

BFS, DFS, topo sort, union-find

### Pattern primer: Graphs

| Pattern | When | Skeleton |
|---------|------|----------|
| BFS | shortest path unweighted | queue + visited |
| DFS | explore components / paths | stack or recursive |
| Topo sort | dependencies / course schedule | Kahn or DFS postorder |
| Union-find | connectivity / components | parent + rank arrays |


## 1. Clone Grah

**LeetCode 133 · Medium · Blind 75**

Source: [`code/graph/p01_clone_graph.py`](code/graph/p01_clone_graph.py)

### How to recognize this pattern

See batch pattern primer — map problem structure to the matching template.

### Brute force

Enumerate all possibilities — typically O(n²) or O(n³). Too slow at interview scale for medium/hard constraints.

### Optimal insight

Work through the batch pattern primer, then implement the standard optimal approach for this problem family.

### Solution

```python
class Solution:
    def cloneGraph(self, node: Optional[Node]) -> Optional[Node]:
        if not node:
            return None
        clones: dict[Node, Node] = {}

        def dfs(original: Node) -> Node:
            if original in clones:
                return clones[original]
            copy = Node(original.val)
            clones[original] = copy
            for neighbor in original.neighbors:
                copy.neighbors.append(dfs(neighbor))
            return copy

        return dfs(node)
```

### Complexity

- **Time:** see pattern primer for this family.
- **Space:** typically O(1) to O(n) depending on auxiliary structures.

### Edge cases

Empty input, single element, duplicates, negatives, overflow boundaries.

### Interview follow-ups

1. Can you do it in O(1) extra space?
2. What if the input is streamed?
3. How would you test this in production?

### Related problems

See spaced-repetition table at end of this guide.

### Verification

```
p01_clone_graph.py: all tests passed
```


## 2. Course Schedule

**LeetCode 207 · Medium · Blind 75**

Source: [`code/graph/p02_course_schedule.py`](code/graph/p02_course_schedule.py)

### How to recognize this pattern

See batch pattern primer — map problem structure to the matching template.

### Brute force

Enumerate all possibilities — typically O(n²) or O(n³). Too slow at interview scale for medium/hard constraints.

### Optimal insight

Work through the batch pattern primer, then implement the standard optimal approach for this problem family.

### Solution

```python
class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        graph: list[list[int]] = [[] for _ in range(numCourses)]
        indegree = [0] * numCourses
        for course, prereq in prerequisites:
            graph[prereq].append(course)
            indegree[course] += 1

        queue = deque(i for i in range(numCourses) if indegree[i] == 0)
        taken = 0
        while queue:
            node = queue.popleft()
            taken += 1
            for nxt in graph[node]:
                indegree[nxt] -= 1
                if indegree[nxt] == 0:
                    queue.append(nxt)
        return taken == numCourses
```

### Complexity

- **Time:** see pattern primer for this family.
- **Space:** typically O(1) to O(n) depending on auxiliary structures.

### Edge cases

Empty input, single element, duplicates, negatives, overflow boundaries.

### Interview follow-ups

1. Can you do it in O(1) extra space?
2. What if the input is streamed?
3. How would you test this in production?

### Related problems

See spaced-repetition table at end of this guide.

### Verification

```
p02_course_schedule.py: all tests passed
```


## 3. Acific Atlantic Water Flow

**LeetCode 417 · Medium · Blind 75**

Source: [`code/graph/p03_pacific_atlantic_water_flow.py`](code/graph/p03_pacific_atlantic_water_flow.py)

### How to recognize this pattern

See batch pattern primer — map problem structure to the matching template.

### Brute force

Enumerate all possibilities — typically O(n²) or O(n³). Too slow at interview scale for medium/hard constraints.

### Optimal insight

Work through the batch pattern primer, then implement the standard optimal approach for this problem family.

### Solution

```python
class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        if not heights or not heights[0]:
            return []
        rows, cols = len(heights), len(heights[0])
        pacific = set()
        atlantic = set()

        def dfs(r: int, c: int, visited: set[tuple[int, int]], prev: int) -> None:
            if (r, c) in visited or r < 0 or c < 0 or r >= rows or c >= cols:
                return
            if heights[r][c] < prev:
                return
            visited.add((r, c))
            dfs(r + 1, c, visited, heights[r][c])
            dfs(r - 1, c, visited, heights[r][c])
            dfs(r, c + 1, visited, heights[r][c])
            dfs(r, c - 1, visited, heights[r][c])

        for c in range(cols):
            dfs(0, c, pacific, heights[0][c])
            dfs(rows - 1, c, atlantic, heights[rows - 1][c])
        for r in range(rows):
            dfs(r, 0, pacific, heights[r][0])
            dfs(r, cols - 1, atlantic, heights[r][cols - 1])

        return [[r, c] for r in range(rows) for c in range(cols) if (r, c) in pacific and (r, c) in atlantic]
```

### Complexity

- **Time:** see pattern primer for this family.
- **Space:** typically O(1) to O(n) depending on auxiliary structures.

### Edge cases

Empty input, single element, duplicates, negatives, overflow boundaries.

### Interview follow-ups

1. Can you do it in O(1) extra space?
2. What if the input is streamed?
3. How would you test this in production?

### Related problems

See spaced-repetition table at end of this guide.

### Verification

```
p03_pacific_atlantic_water_flow.py: all tests passed
```


## 4. Number Of Islands

**LeetCode 200 · Medium · Blind 75**

Source: [`code/graph/p04_number_of_islands.py`](code/graph/p04_number_of_islands.py)

### How to recognize this pattern

See batch pattern primer — map problem structure to the matching template.

### Brute force

Enumerate all possibilities — typically O(n²) or O(n³). Too slow at interview scale for medium/hard constraints.

### Optimal insight

Work through the batch pattern primer, then implement the standard optimal approach for this problem family.

### Solution

```python
class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        if not grid or not grid[0]:
            return 0
        rows, cols = len(grid), len(grid[0])
        count = 0

        def dfs(r: int, c: int) -> None:
            if r < 0 or c < 0 or r >= rows or c >= cols or grid[r][c] != "1":
                return
            grid[r][c] = "0"
            dfs(r + 1, c)
            dfs(r - 1, c)
            dfs(r, c + 1)
            dfs(r, c - 1)

        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == "1":
                    count += 1
                    dfs(r, c)
        return count
```

### Complexity

- **Time:** see pattern primer for this family.
- **Space:** typically O(1) to O(n) depending on auxiliary structures.

### Edge cases

Empty input, single element, duplicates, negatives, overflow boundaries.

### Interview follow-ups

1. Can you do it in O(1) extra space?
2. What if the input is streamed?
3. How would you test this in production?

### Related problems

See spaced-repetition table at end of this guide.

### Verification

```
p04_number_of_islands.py: all tests passed
```


## 5. Longest Consecutive Sequence

**LeetCode 128 · Medium · Blind 75**

Source: [`code/graph/p05_longest_consecutive_sequence.py`](code/graph/p05_longest_consecutive_sequence.py)

### How to recognize this pattern

See batch pattern primer — map problem structure to the matching template.

### Brute force

Enumerate all possibilities — typically O(n²) or O(n³). Too slow at interview scale for medium/hard constraints.

### Optimal insight

Work through the batch pattern primer, then implement the standard optimal approach for this problem family.

### Solution

```python
class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        num_set = set(nums)
        best = 0
        for num in num_set:
            if num - 1 not in num_set:
                current = num
                length = 1
                while current + 1 in num_set:
                    current += 1
                    length += 1
                best = max(best, length)
        return best
```

### Complexity

- **Time:** see pattern primer for this family.
- **Space:** typically O(1) to O(n) depending on auxiliary structures.

### Edge cases

Empty input, single element, duplicates, negatives, overflow boundaries.

### Interview follow-ups

1. Can you do it in O(1) extra space?
2. What if the input is streamed?
3. How would you test this in production?

### Related problems

See spaced-repetition table at end of this guide.

### Verification

```
p05_longest_consecutive_sequence.py: all tests passed
```


## 6. Alien Dictionary

**LeetCode 269 · Medium · Blind 75**

Source: [`code/graph/p06_alien_dictionary.py`](code/graph/p06_alien_dictionary.py)

### How to recognize this pattern

See batch pattern primer — map problem structure to the matching template.

### Brute force

Enumerate all possibilities — typically O(n²) or O(n³). Too slow at interview scale for medium/hard constraints.

### Optimal insight

Work through the batch pattern primer, then implement the standard optimal approach for this problem family.

### Solution

```python
class Solution:
    def alienOrder(self, words: List[str]) -> str:
        graph: dict[str, set[str]] = {c: set() for word in words for c in word}
        indegree = {c: 0 for c in graph}

        for i in range(len(words) - 1):
            w1, w2 = words[i], words[i + 1]
            if len(w1) > len(w2) and w1.startswith(w2):
                return ""
            for c1, c2 in zip(w1, w2):
                if c1 != c2:
                    if c2 not in graph[c1]:
                        graph[c1].add(c2)
                        indegree[c2] += 1
                    break

        queue = deque([c for c in indegree if indegree[c] == 0])
        order: list[str] = []
        while queue:
            char = queue.popleft()
            order.append(char)
            for nxt in graph[char]:
                indegree[nxt] -= 1
                if indegree[nxt] == 0:
                    queue.append(nxt)

        if len(order) != len(indegree):
            return ""
        return "".join(order)
```

### Complexity

- **Time:** see pattern primer for this family.
- **Space:** typically O(1) to O(n) depending on auxiliary structures.

### Edge cases

Empty input, single element, duplicates, negatives, overflow boundaries.

### Interview follow-ups

1. Can you do it in O(1) extra space?
2. What if the input is streamed?
3. How would you test this in production?

### Related problems

See spaced-repetition table at end of this guide.

### Verification

```
p06_alien_dictionary.py: all tests passed
```


## 7. Grah Valid Tree

**LeetCode 261 · Medium · Blind 75**

Source: [`code/graph/p07_graph_valid_tree.py`](code/graph/p07_graph_valid_tree.py)

### How to recognize this pattern

See batch pattern primer — map problem structure to the matching template.

### Brute force

Enumerate all possibilities — typically O(n²) or O(n³). Too slow at interview scale for medium/hard constraints.

### Optimal insight

Work through the batch pattern primer, then implement the standard optimal approach for this problem family.

### Solution

```python
class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        if len(edges) != n - 1:
            return False
        parent = list(range(n))

        def find(x: int) -> int:
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        def union(a: int, b: int) -> bool:
            ra, rb = find(a), find(b)
            if ra == rb:
                return False
            parent[ra] = rb
            return True

        for u, v in edges:
            if not union(u, v):
                return False
        return True
```

### Complexity

- **Time:** see pattern primer for this family.
- **Space:** typically O(1) to O(n) depending on auxiliary structures.

### Edge cases

Empty input, single element, duplicates, negatives, overflow boundaries.

### Interview follow-ups

1. Can you do it in O(1) extra space?
2. What if the input is streamed?
3. How would you test this in production?

### Related problems

See spaced-repetition table at end of this guide.

### Verification

```
p07_graph_valid_tree.py: all tests passed
```


## 8. Number Of Connected Comonents

**LeetCode 323 · Medium · Blind 75**

Source: [`code/graph/p08_number_of_connected_components.py`](code/graph/p08_number_of_connected_components.py)

### How to recognize this pattern

See batch pattern primer — map problem structure to the matching template.

### Brute force

Enumerate all possibilities — typically O(n²) or O(n³). Too slow at interview scale for medium/hard constraints.

### Optimal insight

Work through the batch pattern primer, then implement the standard optimal approach for this problem family.

### Solution

```python
class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        parent = list(range(n))

        def find(x: int) -> int:
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        def union(a: int, b: int) -> None:
            ra, rb = find(a), find(b)
            if ra != rb:
                parent[ra] = rb

        for u, v in edges:
            union(u, v)
        return len({find(i) for i in range(n)})
```

### Complexity

- **Time:** see pattern primer for this family.
- **Space:** typically O(1) to O(n) depending on auxiliary structures.

### Edge cases

Empty input, single element, duplicates, negatives, overflow boundaries.

### Interview follow-ups

1. Can you do it in O(1) extra space?
2. What if the input is streamed?
3. How would you test this in production?

### Related problems

See spaced-repetition table at end of this guide.

### Verification

```
p08_number_of_connected_components.py: all tests passed
```


## Spaced repetition

| Problem | Cold solve? | Re-attempt | +1 week | +1 month |
|---------|-------------|------------|---------|----------|
| Clone Grah | ☐ cold solve | +3d | +1w | +1mo |
| Course Schedule | ☐ cold solve | +3d | +1w | +1mo |
| Acific Atlantic Water Flow | ☐ cold solve | +3d | +1w | +1mo |
| Number Of Islands | ☐ cold solve | +3d | +1w | +1mo |
| Longest Consecutive Sequence | ☐ cold solve | +3d | +1w | +1mo |
| Alien Dictionary | ☐ cold solve | +3d | +1w | +1mo |
| Grah Valid Tree | ☐ cold solve | +3d | +1w | +1mo |
| Number Of Connected Comonents | ☐ cold solve | +3d | +1w | +1mo |