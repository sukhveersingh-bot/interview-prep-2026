# Blind 75 — Dynamic Programming

1-D and 2-D DP recipes

### Pattern primer: Dynamic Programming

1. Define state `dp[i]` (or `dp[i][j]`).
2. Base cases first.
3. Recurrence from smaller states.
4. Return target state.

```python
# 1-D DP skeleton
dp = [0] * (n + 1)
dp[0] = base
for i in range(1, n + 1):
    dp[i] = best(dp[j] + cost for j in prev_states(i))
return dp[n]
```


## 1. Climbing Stairs

**LeetCode 70 · Easy · Blind 75**

Source: [`code/dynamic_programming/p01_climbing_stairs.py`](code/dynamic_programming/p01_climbing_stairs.py)

### How to recognize this pattern

See batch pattern primer — map problem structure to the matching template.

### Brute force

Enumerate all possibilities — typically O(n²) or O(n³). Too slow at interview scale for medium/hard constraints.

### Optimal insight

Work through the batch pattern primer, then implement the standard optimal approach for this problem family.

### Solution

```python
class Solution:
    def climbStairs(self, n: int) -> int:
        if n <= 2:
            return n
        prev2, prev1 = 1, 2
        for _ in range(3, n + 1):
            prev2, prev1 = prev1, prev2 + prev1
        return prev1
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
p01_climbing_stairs: all tests passed
```


## 2. Coin Change

**LeetCode 322 · Medium · Blind 75**

Source: [`code/dynamic_programming/p02_coin_change.py`](code/dynamic_programming/p02_coin_change.py)

### How to recognize this pattern

See batch pattern primer — map problem structure to the matching template.

### Brute force

Enumerate all possibilities — typically O(n²) or O(n³). Too slow at interview scale for medium/hard constraints.

### Optimal insight

Work through the batch pattern primer, then implement the standard optimal approach for this problem family.

### Solution

```python
class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        dp = [amount + 1] * (amount + 1)
        dp[0] = 0
        for a in range(1, amount + 1):
            for coin in coins:
                if coin <= a:
                    dp[a] = min(dp[a], dp[a - coin] + 1)
        return dp[amount] if dp[amount] <= amount else -1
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
p02_coin_change: all tests passed
```


## 3. Longest Increasing Subsequence

**LeetCode 300 · Medium · Blind 75**

Source: [`code/dynamic_programming/p03_longest_increasing_subsequence.py`](code/dynamic_programming/p03_longest_increasing_subsequence.py)

### How to recognize this pattern

See batch pattern primer — map problem structure to the matching template.

### Brute force

Enumerate all possibilities — typically O(n²) or O(n³). Too slow at interview scale for medium/hard constraints.

### Optimal insight

Work through the batch pattern primer, then implement the standard optimal approach for this problem family.

### Solution

```python
class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        tails: List[int] = []
        for num in nums:
            pos = bisect.bisect_left(tails, num)
            if pos == len(tails):
                tails.append(num)
            else:
                tails[pos] = num
        return len(tails)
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
p03_longest_increasing_subsequence: all tests passed
```


## 4. Longest Common Subsequence

**LeetCode 1143 · Medium · Blind 75**

Source: [`code/dynamic_programming/p04_longest_common_subsequence.py`](code/dynamic_programming/p04_longest_common_subsequence.py)

### How to recognize this pattern

See batch pattern primer — map problem structure to the matching template.

### Brute force

Enumerate all possibilities — typically O(n²) or O(n³). Too slow at interview scale for medium/hard constraints.

### Optimal insight

Work through the batch pattern primer, then implement the standard optimal approach for this problem family.

### Solution

```python
class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        m, n = len(text1), len(text2)
        prev = [0] * (n + 1)
        for i in range(1, m + 1):
            curr = [0] * (n + 1)
            for j in range(1, n + 1):
                if text1[i - 1] == text2[j - 1]:
                    curr[j] = prev[j - 1] + 1
                else:
                    curr[j] = max(prev[j], curr[j - 1])
            prev = curr
        return prev[n]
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
p04_longest_common_subsequence: all tests passed
```


## 5. Word Break

**LeetCode 139 · Medium · Blind 75**

Source: [`code/dynamic_programming/p05_word_break.py`](code/dynamic_programming/p05_word_break.py)

### How to recognize this pattern

See batch pattern primer — map problem structure to the matching template.

### Brute force

Enumerate all possibilities — typically O(n²) or O(n³). Too slow at interview scale for medium/hard constraints.

### Optimal insight

Work through the batch pattern primer, then implement the standard optimal approach for this problem family.

### Solution

```python
class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        word_set = set(wordDict)
        n = len(s)
        dp = [False] * (n + 1)
        dp[0] = True
        for end in range(1, n + 1):
            for start in range(end):
                if dp[start] and s[start:end] in word_set:
                    dp[end] = True
                    break
        return dp[n]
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
p05_word_break: all tests passed
```


## 6. Combination Sum Iv

**LeetCode 377 · Medium · Blind 75**

Source: [`code/dynamic_programming/p06_combination_sum_iv.py`](code/dynamic_programming/p06_combination_sum_iv.py)

### How to recognize this pattern

See batch pattern primer — map problem structure to the matching template.

### Brute force

Enumerate all possibilities — typically O(n²) or O(n³). Too slow at interview scale for medium/hard constraints.

### Optimal insight

Work through the batch pattern primer, then implement the standard optimal approach for this problem family.

### Solution

```python
class Solution:
    def combinationSum4(self, nums: List[int], target: int) -> int:
        dp = [0] * (target + 1)
        dp[0] = 1
        for amount in range(1, target + 1):
            for num in nums:
                if num <= amount:
                    dp[amount] += dp[amount - num]
        return dp[target]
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
p06_combination_sum_iv: all tests passed
```


## 7. House Robber

**LeetCode 198 · Medium · Blind 75**

Source: [`code/dynamic_programming/p07_house_robber.py`](code/dynamic_programming/p07_house_robber.py)

### How to recognize this pattern

See batch pattern primer — map problem structure to the matching template.

### Brute force

Enumerate all possibilities — typically O(n²) or O(n³). Too slow at interview scale for medium/hard constraints.

### Optimal insight

Work through the batch pattern primer, then implement the standard optimal approach for this problem family.

### Solution

```python
class Solution:
    def rob(self, nums: List[int]) -> int:
        prev2, prev1 = 0, 0
        for num in nums:
            prev2, prev1 = prev1, max(prev1, prev2 + num)
        return prev1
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
p07_house_robber: all tests passed
```


## 8. House Robber Ii

**LeetCode 213 · Medium · Blind 75**

Source: [`code/dynamic_programming/p08_house_robber_ii.py`](code/dynamic_programming/p08_house_robber_ii.py)

### How to recognize this pattern

See batch pattern primer — map problem structure to the matching template.

### Brute force

Enumerate all possibilities — typically O(n²) or O(n³). Too slow at interview scale for medium/hard constraints.

### Optimal insight

Work through the batch pattern primer, then implement the standard optimal approach for this problem family.

### Solution

```python
class Solution:
    def rob(self, nums: List[int]) -> int:
        if len(nums) == 1:
            return nums[0]

        def rob_linear(houses: List[int]) -> int:
            prev2, prev1 = 0, 0
            for num in houses:
                prev2, prev1 = prev1, max(prev1, prev2 + num)
            return prev1

        return max(rob_linear(nums[:-1]), rob_linear(nums[1:]))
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
p08_house_robber_ii: all tests passed
```


## 9. Decode Ways

**LeetCode 91 · Medium · Blind 75**

Source: [`code/dynamic_programming/p09_decode_ways.py`](code/dynamic_programming/p09_decode_ways.py)

### How to recognize this pattern

See batch pattern primer — map problem structure to the matching template.

### Brute force

Enumerate all possibilities — typically O(n²) or O(n³). Too slow at interview scale for medium/hard constraints.

### Optimal insight

Work through the batch pattern primer, then implement the standard optimal approach for this problem family.

### Solution

```python
class Solution:
    def numDecodings(self, s: str) -> int:
        if not s or s[0] == "0":
            return 0
        n = len(s)
        prev2, prev1 = 1, 1
        for i in range(1, n):
            curr = 0
            if s[i] != "0":
                curr += prev1
            two_digit = int(s[i - 1 : i + 1])
            if 10 <= two_digit <= 26:
                curr += prev2
            prev2, prev1 = prev1, curr
        return prev1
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
p09_decode_ways: all tests passed
```


## 10. Unique Aths

**LeetCode 62 · Medium · Blind 75**

Source: [`code/dynamic_programming/p10_unique_paths.py`](code/dynamic_programming/p10_unique_paths.py)

### How to recognize this pattern

See batch pattern primer — map problem structure to the matching template.

### Brute force

Enumerate all possibilities — typically O(n²) or O(n³). Too slow at interview scale for medium/hard constraints.

### Optimal insight

Work through the batch pattern primer, then implement the standard optimal approach for this problem family.

### Solution

```python
class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        row = [1] * n
        for _ in range(1, m):
            for col in range(1, n):
                row[col] += row[col - 1]
        return row[n - 1]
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
p10_unique_paths: all tests passed
```


## 11. Jum Game

**LeetCode 55 · Medium · Blind 75**

Source: [`code/dynamic_programming/p11_jump_game.py`](code/dynamic_programming/p11_jump_game.py)

### How to recognize this pattern

See batch pattern primer — map problem structure to the matching template.

### Brute force

Enumerate all possibilities — typically O(n²) or O(n³). Too slow at interview scale for medium/hard constraints.

### Optimal insight

Work through the batch pattern primer, then implement the standard optimal approach for this problem family.

### Solution

```python
class Solution:
    def canJump(self, nums: List[int]) -> bool:
        goal = len(nums) - 1
        for i in range(len(nums) - 2, -1, -1):
            if i + nums[i] >= goal:
                goal = i
        return goal == 0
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
p11_jump_game: all tests passed
```


## Spaced repetition

| Problem | Cold solve? | Re-attempt | +1 week | +1 month |
|---------|-------------|------------|---------|----------|
| Climbing Stairs | ☐ cold solve | +3d | +1w | +1mo |
| Coin Change | ☐ cold solve | +3d | +1w | +1mo |
| Longest Increasing Subsequence | ☐ cold solve | +3d | +1w | +1mo |
| Longest Common Subsequence | ☐ cold solve | +3d | +1w | +1mo |
| Word Break | ☐ cold solve | +3d | +1w | +1mo |
| Combination Sum Iv | ☐ cold solve | +3d | +1w | +1mo |
| House Robber | ☐ cold solve | +3d | +1w | +1mo |
| House Robber Ii | ☐ cold solve | +3d | +1w | +1mo |
| Decode Ways | ☐ cold solve | +3d | +1w | +1mo |
| Unique Aths | ☐ cold solve | +3d | +1w | +1mo |
| Jum Game | ☐ cold solve | +3d | +1w | +1mo |