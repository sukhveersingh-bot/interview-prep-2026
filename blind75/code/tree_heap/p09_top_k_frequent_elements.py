"""LeetCode 347 — Top K Frequent Elements."""
from typing import List
from collections import Counter
import heapq


class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = Counter(nums)
        return heapq.nlargest(k, count.keys(), key=count.get)


if __name__ == "__main__":
    sol = Solution()
    assert sorted(sol.topKFrequent([1, 1, 1, 2, 2, 3], 2)) == [1, 2]
    assert sol.topKFrequent([1], 1) == [1]
    assert sorted(sol.topKFrequent([4, 4, 4, 5, 5, 6], 2)) == [4, 5]
    assert sol.topKFrequent([1, 2], 2) == [1, 2] or sol.topKFrequent([1, 2], 2) == [2, 1]
    print("p09_top_k_frequent_elements.py: all tests passed")
