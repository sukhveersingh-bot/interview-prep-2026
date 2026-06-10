# Blind 75 — Array

Arrays, two pointers, prefix tricks

### Pattern primer: Arrays

| Pattern | Template cue | Complexity |
|---------|--------------|------------|
| Two pointers | sorted array, pair sum, palindrome | O(n) |
| Prefix / hash map | subarray sum, frequency | O(n) |
| Kadane | max subarray / product | O(n) |
| Binary search on answer | rotated sorted, min in rotated | O(log n) |

```python
# Two pointers skeleton
left, right = 0, len(nums) - 1
while left < right:
    # move left or right based on condition
    ...
```


## 1. Two Sum

**LeetCode 1 · Easy · Hash map complement — Blind 75**

Source: [`code/array/p01_two_sum.py`](code/array/p01_two_sum.py)

### How to recognize this pattern

See batch pattern primer — map problem structure to the matching template.

### Brute force

Enumerate all possibilities — typically O(n²) or O(n³). Too slow at interview scale for medium/hard constraints.

### Optimal insight

Work through the batch pattern primer, then implement the standard optimal approach for this problem family.

### Solution

```python
class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen: dict[int, int] = {}
        for i, num in enumerate(nums):
            complement = target - num
            if complement in seen:
                return [seen[complement], i]
            seen[num] = i
        return []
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
p01_two_sum.py: all tests passed
```


## 2. Best Time to Buy and Sell Stock

**LeetCode 121 · Easy · One-pass min price — Blind 75**

Source: [`code/array/p02_best_time_to_buy_and_sell_stock.py`](code/array/p02_best_time_to_buy_and_sell_stock.py)

### How to recognize this pattern

See batch pattern primer — map problem structure to the matching template.

### Brute force

Enumerate all possibilities — typically O(n²) or O(n³). Too slow at interview scale for medium/hard constraints.

### Optimal insight

Work through the batch pattern primer, then implement the standard optimal approach for this problem family.

### Solution

```python
class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        min_price = float("inf")
        best = 0
        for price in prices:
            min_price = min(min_price, price)
            best = max(best, price - min_price)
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
p02_best_time_to_buy_and_sell_stock.py: all tests passed
```


## 3. Contains Duplicate

**LeetCode 217 · Easy · Set membership — Blind 75**

Source: [`code/array/p03_contains_duplicate.py`](code/array/p03_contains_duplicate.py)

### How to recognize this pattern

See batch pattern primer — map problem structure to the matching template.

### Brute force

Enumerate all possibilities — typically O(n²) or O(n³). Too slow at interview scale for medium/hard constraints.

### Optimal insight

Work through the batch pattern primer, then implement the standard optimal approach for this problem family.

### Solution

```python
class Solution:
    def containsDuplicate(self, nums: List[int]) -> bool:
        seen: set[int] = set()
        for num in nums:
            if num in seen:
                return True
            seen.add(num)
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
p03_contains_duplicate.py: all tests passed
```


## 4. Product of Array Except Self

**LeetCode 238 · Medium · Prefix/suffix products — Blind 75**

Source: [`code/array/p04_product_of_array_except_self.py`](code/array/p04_product_of_array_except_self.py)

### How to recognize this pattern

See batch pattern primer — map problem structure to the matching template.

### Brute force

Enumerate all possibilities — typically O(n²) or O(n³). Too slow at interview scale for medium/hard constraints.

### Optimal insight

Work through the batch pattern primer, then implement the standard optimal approach for this problem family.

### Solution

```python
class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        result = [1] * n
        prefix = 1
        for i in range(n):
            result[i] = prefix
            prefix *= nums[i]
        suffix = 1
        for i in range(n - 1, -1, -1):
            result[i] *= suffix
            suffix *= nums[i]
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
p04_product_of_array_except_self.py: all tests passed
```


## 5. Maximum Subarray

**LeetCode 53 · Medium · Kadane — Blind 75 / NeetCode 150**

Source: [`code/array/p05_maximum_subarray.py`](code/array/p05_maximum_subarray.py)

### How to recognize this pattern

See batch pattern primer — map problem structure to the matching template.

### Brute force

Enumerate all possibilities — typically O(n²) or O(n³). Too slow at interview scale for medium/hard constraints.

### Optimal insight

Work through the batch pattern primer, then implement the standard optimal approach for this problem family.

### Solution

```python
class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        current = best = nums[0]
        for num in nums[1:]:
            current = max(num, current + num)
            best = max(best, current)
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
p05_maximum_subarray.py: all tests passed
```


## 6. Maximum Product Subarray

**LeetCode 152 · Medium · Kadane variant — Blind 75**

Source: [`code/array/p06_maximum_product_subarray.py`](code/array/p06_maximum_product_subarray.py)

### How to recognize this pattern

See batch pattern primer — map problem structure to the matching template.

### Brute force

Enumerate all possibilities — typically O(n²) or O(n³). Too slow at interview scale for medium/hard constraints.

### Optimal insight

Work through the batch pattern primer, then implement the standard optimal approach for this problem family.

### Solution

```python
class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        best = nums[0]
        cur_max = cur_min = nums[0]
        for num in nums[1:]:
            candidates = (num, cur_max * num, cur_min * num)
            cur_max = max(candidates)
            cur_min = min(candidates)
            best = max(best, cur_max)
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
p06_maximum_product_subarray.py: all tests passed
```


## 7. Find Minimum in Rotated Sorted Array

**LeetCode 153 · Medium · Binary search — Blind 75**

Source: [`code/array/p07_find_minimum_in_rotated_sorted_array.py`](code/array/p07_find_minimum_in_rotated_sorted_array.py)

### How to recognize this pattern

See batch pattern primer — map problem structure to the matching template.

### Brute force

Enumerate all possibilities — typically O(n²) or O(n³). Too slow at interview scale for medium/hard constraints.

### Optimal insight

Work through the batch pattern primer, then implement the standard optimal approach for this problem family.

### Solution

```python
class Solution:
    def findMin(self, nums: List[int]) -> int:
        left, right = 0, len(nums) - 1
        while left < right:
            mid = (left + right) // 2
            if nums[mid] > nums[right]:
                left = mid + 1
            else:
                right = mid
        return nums[left]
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
p07_find_minimum_in_rotated_sorted_array.py: all tests passed
```


## 8. Search in Rotated Sorted Array

**LeetCode 33 · Medium · Binary search — Blind 75**

Source: [`code/array/p08_search_in_rotated_sorted_array.py`](code/array/p08_search_in_rotated_sorted_array.py)

### How to recognize this pattern

See batch pattern primer — map problem structure to the matching template.

### Brute force

Enumerate all possibilities — typically O(n²) or O(n³). Too slow at interview scale for medium/hard constraints.

### Optimal insight

Work through the batch pattern primer, then implement the standard optimal approach for this problem family.

### Solution

```python
class Solution:
    def search(self, nums: List[int], target: int) -> int:
        left, right = 0, len(nums) - 1
        while left <= right:
            mid = (left + right) // 2
            if nums[mid] == target:
                return mid
            if nums[left] <= nums[mid]:
                if nums[left] <= target < nums[mid]:
                    right = mid - 1
                else:
                    left = mid + 1
            else:
                if nums[mid] < target <= nums[right]:
                    left = mid + 1
                else:
                    right = mid - 1
        return -1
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
p08_search_in_rotated_sorted_array.py: all tests passed
```


## 9. 3Sum

**LeetCode 15 · Medium · Sort + two pointers — Blind 75**

Source: [`code/array/p09_3sum.py`](code/array/p09_3sum.py)

### How to recognize this pattern

See batch pattern primer — map problem structure to the matching template.

### Brute force

Enumerate all possibilities — typically O(n²) or O(n³). Too slow at interview scale for medium/hard constraints.

### Optimal insight

Work through the batch pattern primer, then implement the standard optimal approach for this problem family.

### Solution

```python
class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        result: List[List[int]] = []
        n = len(nums)
        for i in range(n - 2):
            if i > 0 and nums[i] == nums[i - 1]:
                continue
            left, right = i + 1, n - 1
            while left < right:
                total = nums[i] + nums[left] + nums[right]
                if total == 0:
                    result.append([nums[i], nums[left], nums[right]])
                    left += 1
                    right -= 1
                    while left < right and nums[left] == nums[left - 1]:
                        left += 1
                    while left < right and nums[right] == nums[right + 1]:
                        right -= 1
                elif total < 0:
                    left += 1
                else:
                    right -= 1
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
p09_3sum.py: all tests passed
```


## 10. Container With Most Water

**LeetCode 11 · Medium · Two pointers — Blind 75**

Source: [`code/array/p10_container_with_most_water.py`](code/array/p10_container_with_most_water.py)

### How to recognize this pattern

See batch pattern primer — map problem structure to the matching template.

### Brute force

Enumerate all possibilities — typically O(n²) or O(n³). Too slow at interview scale for medium/hard constraints.

### Optimal insight

Work through the batch pattern primer, then implement the standard optimal approach for this problem family.

### Solution

```python
class Solution:
    def maxArea(self, height: List[int]) -> int:
        left, right = 0, len(height) - 1
        best = 0
        while left < right:
            width = right - left
            area = width * min(height[left], height[right])
            best = max(best, area)
            if height[left] < height[right]:
                left += 1
            else:
                right -= 1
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
p10_container_with_most_water.py: all tests passed
```


## Spaced repetition

| Problem | Cold solve? | Re-attempt | +1 week | +1 month |
|---------|-------------|------------|---------|----------|
| Two Sum | ☐ cold solve | +3d | +1w | +1mo |
| Best Time to Buy and Sell Stock | ☐ cold solve | +3d | +1w | +1mo |
| Contains Duplicate | ☐ cold solve | +3d | +1w | +1mo |
| Product of Array Except Self | ☐ cold solve | +3d | +1w | +1mo |
| Maximum Subarray | ☐ cold solve | +3d | +1w | +1mo |
| Maximum Product Subarray | ☐ cold solve | +3d | +1w | +1mo |
| Find Minimum in Rotated Sorted Array | ☐ cold solve | +3d | +1w | +1mo |
| Search in Rotated Sorted Array | ☐ cold solve | +3d | +1w | +1mo |
| 3Sum | ☐ cold solve | +3d | +1w | +1mo |
| Container With Most Water | ☐ cold solve | +3d | +1w | +1mo |