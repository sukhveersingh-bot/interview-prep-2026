# Blind 75 — Interval + Linked List

Intervals and list manipulation

### Pattern primer: Intervals + Linked Lists

**Intervals:** sort by start; merge overlapping; sweep with min-heap for meeting rooms.

**Linked lists:** dummy head node; fast/slow pointers for cycle and middle; reverse in-place.


## 1. Insert Interval

**LeetCode 57 · Medium · Blind 75**

Source: [`code/interval_linked_list/p01_insert_interval.py`](code/interval_linked_list/p01_insert_interval.py)

### How to recognize this pattern

See batch pattern primer — map problem structure to the matching template.

### Brute force

Enumerate all possibilities — typically O(n²) or O(n³). Too slow at interview scale for medium/hard constraints.

### Optimal insight

Work through the batch pattern primer, then implement the standard optimal approach for this problem family.

### Solution

```python
class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        result: List[List[int]] = []
        i = 0
        n = len(intervals)

        while i < n and intervals[i][1] < newInterval[0]:
            result.append(intervals[i])
            i += 1

        while i < n and intervals[i][0] <= newInterval[1]:
            newInterval[0] = min(newInterval[0], intervals[i][0])
            newInterval[1] = max(newInterval[1], intervals[i][1])
            i += 1
        result.append(newInterval)

        while i < n:
            result.append(intervals[i])
            i += 1
        return result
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
p01_insert_interval.py: all tests passed
```


## 2. Merge Intervals

**LeetCode 56 · Medium · Blind 75**

Source: [`code/interval_linked_list/p02_merge_intervals.py`](code/interval_linked_list/p02_merge_intervals.py)

### How to recognize this pattern

See batch pattern primer — map problem structure to the matching template.

### Brute force

Enumerate all possibilities — typically O(n²) or O(n³). Too slow at interview scale for medium/hard constraints.

### Optimal insight

Work through the batch pattern primer, then implement the standard optimal approach for this problem family.

### Solution

```python
class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        if not intervals:
            return []
        intervals.sort(key=lambda x: x[0])
        merged = [intervals[0]]
        for start, end in intervals[1:]:
            if start <= merged[-1][1]:
                merged[-1][1] = max(merged[-1][1], end)
            else:
                merged.append([start, end])
        return merged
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
p02_merge_intervals.py: all tests passed
```


## 3. Non Overlaing Intervals

**LeetCode 435 · Medium · Blind 75**

Source: [`code/interval_linked_list/p03_non_overlapping_intervals.py`](code/interval_linked_list/p03_non_overlapping_intervals.py)

### How to recognize this pattern

See batch pattern primer — map problem structure to the matching template.

### Brute force

Enumerate all possibilities — typically O(n²) or O(n³). Too slow at interview scale for medium/hard constraints.

### Optimal insight

Work through the batch pattern primer, then implement the standard optimal approach for this problem family.

### Solution

```python
class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        if not intervals:
            return 0
        intervals.sort(key=lambda x: x[1])
        removals = 0
        prev_end = intervals[0][1]
        for start, end in intervals[1:]:
            if start < prev_end:
                removals += 1
            else:
                prev_end = end
        return removals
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
p03_non_overlapping_intervals.py: all tests passed
```


## 4. Meeting Rooms

**LeetCode 252 · Medium · Blind 75**

Source: [`code/interval_linked_list/p04_meeting_rooms.py`](code/interval_linked_list/p04_meeting_rooms.py)

### How to recognize this pattern

See batch pattern primer — map problem structure to the matching template.

### Brute force

Enumerate all possibilities — typically O(n²) or O(n³). Too slow at interview scale for medium/hard constraints.

### Optimal insight

Work through the batch pattern primer, then implement the standard optimal approach for this problem family.

### Solution

```python
class Solution:
    def canAttendMeetings(self, intervals: List[List[int]]) -> bool:
        intervals.sort(key=lambda x: x[0])
        for i in range(1, len(intervals)):
            if intervals[i][0] < intervals[i - 1][1]:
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
p04_meeting_rooms.py: all tests passed
```


## 5. Meeting Rooms Ii

**LeetCode 253 · Medium · Blind 75**

Source: [`code/interval_linked_list/p05_meeting_rooms_ii.py`](code/interval_linked_list/p05_meeting_rooms_ii.py)

### How to recognize this pattern

See batch pattern primer — map problem structure to the matching template.

### Brute force

Enumerate all possibilities — typically O(n²) or O(n³). Too slow at interview scale for medium/hard constraints.

### Optimal insight

Work through the batch pattern primer, then implement the standard optimal approach for this problem family.

### Solution

```python
class Solution:
    def minMeetingRooms(self, intervals: List[List[int]]) -> int:
        if not intervals:
            return 0
        starts = sorted(i[0] for i in intervals)
        ends = sorted(i[1] for i in intervals)
        rooms = 0
        max_rooms = 0
        s = e = 0
        while s < len(starts):
            if starts[s] < ends[e]:
                rooms += 1
                max_rooms = max(max_rooms, rooms)
                s += 1
            else:
                rooms -= 1
                e += 1
        return max_rooms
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
p05_meeting_rooms_ii.py: all tests passed
```


## 6. Reverse Linked List

**LeetCode 206 · Easy · Blind 75**

Source: [`code/interval_linked_list/p06_reverse_linked_list.py`](code/interval_linked_list/p06_reverse_linked_list.py)

### How to recognize this pattern

See batch pattern primer — map problem structure to the matching template.

### Brute force

Enumerate all possibilities — typically O(n²) or O(n³). Too slow at interview scale for medium/hard constraints.

### Optimal insight

Work through the batch pattern primer, then implement the standard optimal approach for this problem family.

### Solution

```python
class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        prev: Optional[ListNode] = None
        curr = head
        while curr:
            nxt = curr.next
            curr.next = prev
            prev = curr
            curr = nxt
        return prev


def build_list(values: list[int]) -> Optional[ListNode]:
    dummy = ListNode(0)
    curr = dummy
    for v in values:
        curr.next = ListNode(v)
        curr = curr.next
    return dummy.next


def list_values(head: Optional[ListNode]) -> list[int]:
    out: list[int] = []
    while head:
        out.append(head.val)
        head = head.next
    return out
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
p06_reverse_linked_list.py: all tests passed
```


## 7. Linked List Cycle

**LeetCode 141 · Medium · Blind 75**

Source: [`code/interval_linked_list/p07_linked_list_cycle.py`](code/interval_linked_list/p07_linked_list_cycle.py)

### How to recognize this pattern

See batch pattern primer — map problem structure to the matching template.

### Brute force

Enumerate all possibilities — typically O(n²) or O(n³). Too slow at interview scale for medium/hard constraints.

### Optimal insight

Work through the batch pattern primer, then implement the standard optimal approach for this problem family.

### Solution

```python
class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        slow = fast = head
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
            if slow is fast:
                return True
        return False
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
p07_linked_list_cycle.py: all tests passed
```


## 8. Merge Two Sorted Lists

**LeetCode 21 · Medium · Blind 75**

Source: [`code/interval_linked_list/p08_merge_two_sorted_lists.py`](code/interval_linked_list/p08_merge_two_sorted_lists.py)

### How to recognize this pattern

See batch pattern primer — map problem structure to the matching template.

### Brute force

Enumerate all possibilities — typically O(n²) or O(n³). Too slow at interview scale for medium/hard constraints.

### Optimal insight

Work through the batch pattern primer, then implement the standard optimal approach for this problem family.

### Solution

```python
class Solution:
    def mergeTwoLists(
        self, list1: Optional[ListNode], list2: Optional[ListNode]
    ) -> Optional[ListNode]:
        dummy = ListNode(0)
        curr = dummy
        while list1 and list2:
            if list1.val <= list2.val:
                curr.next = list1
                list1 = list1.next
            else:
                curr.next = list2
                list2 = list2.next
            curr = curr.next
        curr.next = list1 if list1 else list2
        return dummy.next


def build_list(values: list[int]) -> Optional[ListNode]:
    dummy = ListNode(0)
    curr = dummy
    for v in values:
        curr.next = ListNode(v)
        curr = curr.next
    return dummy.next


def list_values(head: Optional[ListNode]) -> list[int]:
    out: list[int] = []
    while head:
        out.append(head.val)
        head = head.next
    return out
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
p08_merge_two_sorted_lists.py: all tests passed
```


## 9. Merge K Sorted Lists

**LeetCode 23 · Medium · Blind 75**

Source: [`code/interval_linked_list/p09_merge_k_sorted_lists.py`](code/interval_linked_list/p09_merge_k_sorted_lists.py)

### How to recognize this pattern

See batch pattern primer — map problem structure to the matching template.

### Brute force

Enumerate all possibilities — typically O(n²) or O(n³). Too slow at interview scale for medium/hard constraints.

### Optimal insight

Work through the batch pattern primer, then implement the standard optimal approach for this problem family.

### Solution

```python
class Solution:
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        heap: list[tuple[int, int, ListNode]] = []
        for i, node in enumerate(lists):
            if node:
                heapq.heappush(heap, (node.val, i, node))
        dummy = ListNode(0)
        curr = dummy
        while heap:
            _, idx, node = heapq.heappop(heap)
            curr.next = node
            curr = curr.next
            if node.next:
                heapq.heappush(heap, (node.next.val, idx, node.next))
        return dummy.next


def build_list(values: list[int]) -> Optional[ListNode]:
    dummy = ListNode(0)
    curr = dummy
    for v in values:
        curr.next = ListNode(v)
        curr = curr.next
    return dummy.next


def list_values(head: Optional[ListNode]) -> list[int]:
    out: list[int] = []
    while head:
        out.append(head.val)
        head = head.next
    return out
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
p09_merge_k_sorted_lists.py: all tests passed
```


## 10. Remove Nth Node From End

**LeetCode 19 · Medium · Blind 75**

Source: [`code/interval_linked_list/p10_remove_nth_node_from_end.py`](code/interval_linked_list/p10_remove_nth_node_from_end.py)

### How to recognize this pattern

See batch pattern primer — map problem structure to the matching template.

### Brute force

Enumerate all possibilities — typically O(n²) or O(n³). Too slow at interview scale for medium/hard constraints.

### Optimal insight

Work through the batch pattern primer, then implement the standard optimal approach for this problem family.

### Solution

```python
class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        dummy = ListNode(0, head)
        fast = slow = dummy
        for _ in range(n):
            fast = fast.next
        while fast.next:
            fast = fast.next
            slow = slow.next
        slow.next = slow.next.next
        return dummy.next


def build_list(values: list[int]) -> Optional[ListNode]:
    dummy = ListNode(0)
    curr = dummy
    for v in values:
        curr.next = ListNode(v)
        curr = curr.next
    return dummy.next


def list_values(head: Optional[ListNode]) -> list[int]:
    out: list[int] = []
    while head:
        out.append(head.val)
        head = head.next
    return out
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
p10_remove_nth_node_from_end.py: all tests passed
```


## 11. Reorder List

**LeetCode 143 · Medium · Blind 75**

Source: [`code/interval_linked_list/p11_reorder_list.py`](code/interval_linked_list/p11_reorder_list.py)

### How to recognize this pattern

See batch pattern primer — map problem structure to the matching template.

### Brute force

Enumerate all possibilities — typically O(n²) or O(n³). Too slow at interview scale for medium/hard constraints.

### Optimal insight

Work through the batch pattern primer, then implement the standard optimal approach for this problem family.

### Solution

```python
class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        if not head or not head.next:
            return

        slow, fast = head, head
        while fast.next and fast.next.next:
            slow = slow.next
            fast = fast.next.next

        prev: Optional[ListNode] = None
        curr = slow.next
        slow.next = None
        while curr:
            nxt = curr.next
            curr.next = prev
            prev = curr
            curr = nxt

        first, second = head, prev
        while second:
            t1, t2 = first.next, second.next
            first.next = second
            second.next = t1
            first, second = t1, t2


def build_list(values: list[int]) -> Optional[ListNode]:
    dummy = ListNode(0)
    curr = dummy
    for v in values:
        curr.next = ListNode(v)
        curr = curr.next
    return dummy.next


def list_values(head: Optional[ListNode]) -> list[int]:
    out: list[int] = []
    while head:
        out.append(head.val)
        head = head.next
    return out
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
p11_reorder_list.py: all tests passed
```


## Spaced repetition

| Problem | Cold solve? | Re-attempt | +1 week | +1 month |
|---------|-------------|------------|---------|----------|
| Insert Interval | ☐ cold solve | +3d | +1w | +1mo |
| Merge Intervals | ☐ cold solve | +3d | +1w | +1mo |
| Non Overlaing Intervals | ☐ cold solve | +3d | +1w | +1mo |
| Meeting Rooms | ☐ cold solve | +3d | +1w | +1mo |
| Meeting Rooms Ii | ☐ cold solve | +3d | +1w | +1mo |
| Reverse Linked List | ☐ cold solve | +3d | +1w | +1mo |
| Linked List Cycle | ☐ cold solve | +3d | +1w | +1mo |
| Merge Two Sorted Lists | ☐ cold solve | +3d | +1w | +1mo |
| Merge K Sorted Lists | ☐ cold solve | +3d | +1w | +1mo |
| Remove Nth Node From End | ☐ cold solve | +3d | +1w | +1mo |
| Reorder List | ☐ cold solve | +3d | +1w | +1mo |