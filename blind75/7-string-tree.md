# Blind 75 — String + Tree

String patterns and tree traversals

### Pattern primer: String + Tree

**String:** stack for parentheses; expand-around-center for palindromes.

**Tree:** DFS depth/path; BFS level order; serialize with preorder + null markers.


## 1. Valid Arentheses

**LeetCode 20 · Medium · Blind 75**

Source: [`code/string_tree/p01_valid_parentheses.py`](code/string_tree/p01_valid_parentheses.py)

### How to recognize this pattern

See batch pattern primer — map problem structure to the matching template.

### Brute force

Enumerate all possibilities — typically O(n²) or O(n³). Too slow at interview scale for medium/hard constraints.

### Optimal insight

Work through the batch pattern primer, then implement the standard optimal approach for this problem family.

### Solution

```python
class Solution:
    def isValid(self, s: str) -> bool:
        pairs = {")": "(", "]": "[", "}": "{"}
        stack: list[str] = []
        for ch in s:
            if ch in pairs:
                if not stack or stack.pop() != pairs[ch]:
                    return False
            else:
                stack.append(ch)
        return not stack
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
p01_valid_parentheses.py: all tests passed
```


## 2. Valid Alindrome

**LeetCode 125 · Medium · Blind 75**

Source: [`code/string_tree/p02_valid_palindrome.py`](code/string_tree/p02_valid_palindrome.py)

### How to recognize this pattern

See batch pattern primer — map problem structure to the matching template.

### Brute force

Enumerate all possibilities — typically O(n²) or O(n³). Too slow at interview scale for medium/hard constraints.

### Optimal insight

Work through the batch pattern primer, then implement the standard optimal approach for this problem family.

### Solution

```python
class Solution:
    def isPalindrome(self, s: str) -> bool:
        left, right = 0, len(s) - 1
        while left < right:
            while left < right and not s[left].isalnum():
                left += 1
            while left < right and not s[right].isalnum():
                right -= 1
            if s[left].lower() != s[right].lower():
                return False
            left += 1
            right -= 1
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
p02_valid_palindrome.py: all tests passed
```


## 3. Longest Alindromic Substring

**LeetCode 5 · Medium · Blind 75**

Source: [`code/string_tree/p03_longest_palindromic_substring.py`](code/string_tree/p03_longest_palindromic_substring.py)

### How to recognize this pattern

See batch pattern primer — map problem structure to the matching template.

### Brute force

Enumerate all possibilities — typically O(n²) or O(n³). Too slow at interview scale for medium/hard constraints.

### Optimal insight

Work through the batch pattern primer, then implement the standard optimal approach for this problem family.

### Solution

```python
class Solution:
    def longestPalindrome(self, s: str) -> str:
        if not s:
            return ""

        def expand(left: int, right: int) -> tuple[int, int]:
            while left >= 0 and right < len(s) and s[left] == s[right]:
                left -= 1
                right += 1
            return left + 1, right - 1

        best_start, best_end = 0, 0
        for i in range(len(s)):
            l1, r1 = expand(i, i)
            l2, r2 = expand(i, i + 1)
            if r1 - l1 > best_end - best_start:
                best_start, best_end = l1, r1
            if r2 - l2 > best_end - best_start:
                best_start, best_end = l2, r2
        return s[best_start : best_end + 1]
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
p03_longest_palindromic_substring.py: all tests passed
```


## 4. Alindromic Substrings

**LeetCode 647 · Medium · Blind 75**

Source: [`code/string_tree/p04_palindromic_substrings.py`](code/string_tree/p04_palindromic_substrings.py)

### How to recognize this pattern

See batch pattern primer — map problem structure to the matching template.

### Brute force

Enumerate all possibilities — typically O(n²) or O(n³). Too slow at interview scale for medium/hard constraints.

### Optimal insight

Work through the batch pattern primer, then implement the standard optimal approach for this problem family.

### Solution

```python
class Solution:
    def countSubstrings(self, s: str) -> int:
        count = 0

        def expand(left: int, right: int) -> int:
            c = 0
            while left >= 0 and right < len(s) and s[left] == s[right]:
                c += 1
                left -= 1
                right += 1
            return c

        for i in range(len(s)):
            count += expand(i, i)
            count += expand(i, i + 1)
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
p04_palindromic_substrings.py: all tests passed
```


## 5. Encode And Decode Strings

**LeetCode 271 · Medium · Blind 75**

Source: [`code/string_tree/p05_encode_and_decode_strings.py`](code/string_tree/p05_encode_and_decode_strings.py)

### How to recognize this pattern

See batch pattern primer — map problem structure to the matching template.

### Brute force

Enumerate all possibilities — typically O(n²) or O(n³). Too slow at interview scale for medium/hard constraints.

### Optimal insight

Work through the batch pattern primer, then implement the standard optimal approach for this problem family.

### Solution

```python
"""LeetCode 271 — Encode and Decode Strings."""
from typing import List


class Codec:
    def encode(self, strs: List[str]) -> str:
        parts: list[str] = []
        for s in strs:
            parts.append(f"{len(s)}#{s}")
        return "".join(parts)

    def decode(self, s: str) -> List[str]:
        result: list[str] = []
        i = 0
        while i < len(s):
            j = s.index("#", i)
            length = int(s[i:j])
            i = j + 1
            result.append(s[i : i + length])
            i += length
        return result


if __name__ == "__main__":
    codec = Codec()
    original = ["hello", "world", "with#hash", ""]
    encoded = codec.encode(original)
    assert codec.decode(encoded) == original
    assert codec.decode(codec.encode([])) == []
    assert codec.decode(codec.encode(["a"])) == ["a"]
    assert codec.decode(codec.encode(["", ""])) == ["", ""]
    print("p05_encode_and_decode_strings.py: all tests passed")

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
p05_encode_and_decode_strings.py: all tests passed
```


## 6. Maximum Deth Of Binary Tree

**LeetCode 104 · Medium · Blind 75**

Source: [`code/string_tree/p06_maximum_depth_of_binary_tree.py`](code/string_tree/p06_maximum_depth_of_binary_tree.py)

### How to recognize this pattern

See batch pattern primer — map problem structure to the matching template.

### Brute force

Enumerate all possibilities — typically O(n²) or O(n³). Too slow at interview scale for medium/hard constraints.

### Optimal insight

Work through the batch pattern primer, then implement the standard optimal approach for this problem family.

### Solution

```python
class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        if not root:
            return 0
        return 1 + max(self.maxDepth(root.left), self.maxDepth(root.right))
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
p06_maximum_depth_of_binary_tree.py: all tests passed
```


## 7. Same Tree

**LeetCode 100 · Medium · Blind 75**

Source: [`code/string_tree/p07_same_tree.py`](code/string_tree/p07_same_tree.py)

### How to recognize this pattern

See batch pattern primer — map problem structure to the matching template.

### Brute force

Enumerate all possibilities — typically O(n²) or O(n³). Too slow at interview scale for medium/hard constraints.

### Optimal insight

Work through the batch pattern primer, then implement the standard optimal approach for this problem family.

### Solution

```python
class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        if not p and not q:
            return True
        if not p or not q or p.val != q.val:
            return False
        return self.isSameTree(p.left, q.left) and self.isSameTree(p.right, q.right)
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
p07_same_tree.py: all tests passed
```


## 8. Invert Binary Tree

**LeetCode 226 · Medium · Blind 75**

Source: [`code/string_tree/p08_invert_binary_tree.py`](code/string_tree/p08_invert_binary_tree.py)

### How to recognize this pattern

See batch pattern primer — map problem structure to the matching template.

### Brute force

Enumerate all possibilities — typically O(n²) or O(n³). Too slow at interview scale for medium/hard constraints.

### Optimal insight

Work through the batch pattern primer, then implement the standard optimal approach for this problem family.

### Solution

```python
class Solution:
    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        if not root:
            return None
        root.left, root.right = self.invertTree(root.right), self.invertTree(root.left)
        return root


def tree_values(root: Optional[TreeNode]) -> list[int]:
    if not root:
        return []
    return [root.val] + tree_values(root.left) + tree_values(root.right)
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
p08_invert_binary_tree.py: all tests passed
```


## 9. Binary Tree Maximum Ath Sum

**LeetCode 124 · Medium · Blind 75**

Source: [`code/string_tree/p09_binary_tree_maximum_path_sum.py`](code/string_tree/p09_binary_tree_maximum_path_sum.py)

### How to recognize this pattern

See batch pattern primer — map problem structure to the matching template.

### Brute force

Enumerate all possibilities — typically O(n²) or O(n³). Too slow at interview scale for medium/hard constraints.

### Optimal insight

Work through the batch pattern primer, then implement the standard optimal approach for this problem family.

### Solution

```python
class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        self.best = float("-inf")

        def gain(node: Optional[TreeNode]) -> int:
            if not node:
                return 0
            left = max(gain(node.left), 0)
            right = max(gain(node.right), 0)
            self.best = max(self.best, node.val + left + right)
            return node.val + max(left, right)

        gain(root)
        return self.best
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
p09_binary_tree_maximum_path_sum.py: all tests passed
```


## 10. Binary Tree Level Order Traversal

**LeetCode 102 · Medium · Blind 75**

Source: [`code/string_tree/p10_binary_tree_level_order_traversal.py`](code/string_tree/p10_binary_tree_level_order_traversal.py)

### How to recognize this pattern

See batch pattern primer — map problem structure to the matching template.

### Brute force

Enumerate all possibilities — typically O(n²) or O(n³). Too slow at interview scale for medium/hard constraints.

### Optimal insight

Work through the batch pattern primer, then implement the standard optimal approach for this problem family.

### Solution

```python
class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        if not root:
            return []
        result: list[list[int]] = []
        queue: deque[TreeNode] = deque([root])
        while queue:
            level: list[int] = []
            for _ in range(len(queue)):
                node = queue.popleft()
                level.append(node.val)
                if node.left:
                    queue.append(node.left)
                if node.right:
                    queue.append(node.right)
            result.append(level)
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
p10_binary_tree_level_order_traversal.py: all tests passed
```


## 11. Serialize And Deserialize Binary Tree

**LeetCode 297 · Medium · Blind 75**

Source: [`code/string_tree/p11_serialize_and_deserialize_binary_tree.py`](code/string_tree/p11_serialize_and_deserialize_binary_tree.py)

### How to recognize this pattern

See batch pattern primer — map problem structure to the matching template.

### Brute force

Enumerate all possibilities — typically O(n²) or O(n³). Too slow at interview scale for medium/hard constraints.

### Optimal insight

Work through the batch pattern primer, then implement the standard optimal approach for this problem family.

### Solution

```python
"""LeetCode 297 — Serialize and Deserialize Binary Tree."""
from typing import Optional


class TreeNode:
    def __init__(self, val: int = 0, left: Optional["TreeNode"] = None, right: Optional["TreeNode"] = None):
        self.val = val
        self.left = left
        self.right = right


class Codec:
    def serialize(self, root: Optional[TreeNode]) -> str:
        parts: list[str] = []

        def dfs(node: Optional[TreeNode]) -> None:
            if not node:
                parts.append("N")
                return
            parts.append(str(node.val))
            dfs(node.left)
            dfs(node.right)

        dfs(root)
        return ",".join(parts)

    def deserialize(self, data: str) -> Optional[TreeNode]:
        values = iter(data.split(","))

        def dfs() -> Optional[TreeNode]:
            val = next(values)
            if val == "N":
                return None
            node = TreeNode(int(val))
            node.left = dfs()
            node.right = dfs()
            return node

        return dfs()


def tree_values(root: Optional[TreeNode]) -> list[int]:
    if not root:
        return []
    return [root.val] + tree_values(root.left) + tree_values(root.right)


if __name__ == "__main__":
    codec = Codec()
    root = TreeNode(1, TreeNode(2), TreeNode(3, TreeNode(4), TreeNode(5)))
    restored = codec.deserialize(codec.serialize(root))
    assert tree_values(restored) == [1, 2, 3, 4, 5]
    assert codec.deserialize(codec.serialize(None)) is None
    single = TreeNode(7)
    assert tree_values(codec.deserialize(codec.serialize(single))) == [7]
    left_only = TreeNode(1, TreeNode(2), None)
    assert tree_values(codec.deserialize(codec.serialize(left_only))) == [1, 2]
    print("p11_serialize_and_deserialize_binary_tree.py: all tests passed")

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
p11_serialize_and_deserialize_binary_tree.py: all tests passed
```


## Spaced repetition

| Problem | Cold solve? | Re-attempt | +1 week | +1 month |
|---------|-------------|------------|---------|----------|
| Valid Arentheses | ☐ cold solve | +3d | +1w | +1mo |
| Valid Alindrome | ☐ cold solve | +3d | +1w | +1mo |
| Longest Alindromic Substring | ☐ cold solve | +3d | +1w | +1mo |
| Alindromic Substrings | ☐ cold solve | +3d | +1w | +1mo |
| Encode And Decode Strings | ☐ cold solve | +3d | +1w | +1mo |
| Maximum Deth Of Binary Tree | ☐ cold solve | +3d | +1w | +1mo |
| Same Tree | ☐ cold solve | +3d | +1w | +1mo |
| Invert Binary Tree | ☐ cold solve | +3d | +1w | +1mo |
| Binary Tree Maximum Ath Sum | ☐ cold solve | +3d | +1w | +1mo |
| Binary Tree Level Order Traversal | ☐ cold solve | +3d | +1w | +1mo |
| Serialize And Deserialize Binary Tree | ☐ cold solve | +3d | +1w | +1mo |