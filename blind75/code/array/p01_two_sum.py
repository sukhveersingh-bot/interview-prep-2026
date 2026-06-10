"""LeetCode 1 — Two Sum."""
from typing import List


class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen: dict[int, int] = {}
        for i, num in enumerate(nums):
            complement = target - num
            if complement in seen:
                return [seen[complement], i]
            seen[num] = i
        return []


if __name__ == "__main__":
    sol = Solution()
    assert sorted(sol.twoSum([2, 7, 11, 15], 9)) == [0, 1]
    assert sorted(sol.twoSum([3, 2, 4], 6)) == [1, 2]
    assert sorted(sol.twoSum([3, 3], 6)) == [0, 1]
    assert sol.twoSum([1, 2], 10) == []
    print("p01_two_sum.py: all tests passed")
