"""LeetCode 377 — Combination Sum IV."""

from typing import List


class Solution:
    def combinationSum4(self, nums: List[int], target: int) -> int:
        dp = [0] * (target + 1)
        dp[0] = 1
        for amount in range(1, target + 1):
            for num in nums:
                if num <= amount:
                    dp[amount] += dp[amount - num]
        return dp[target]


if __name__ == "__main__":
    s = Solution()
    assert s.combinationSum4([1, 2, 3], 4) == 7
    assert s.combinationSum4([9], 3) == 0
    assert s.combinationSum4([1, 2], 2) == 2
    assert s.combinationSum4([1], 0) == 1  # edge: zero target
    print("p06_combination_sum_iv: all tests passed")
