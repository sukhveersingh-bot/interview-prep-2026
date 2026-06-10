"""LeetCode 268 — Missing Number (Easy)"""

from typing import List


class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        """Find the missing number in [0, n] using XOR."""
        missing = len(nums)
        for i, num in enumerate(nums):
            missing ^= i ^ num
        return missing


if __name__ == "__main__":
    sol = Solution()

    # Example from problem
    assert sol.missingNumber([3, 0, 1]) == 2

    # Missing at end
    assert sol.missingNumber([0, 1]) == 2

    # Single element edge case
    assert sol.missingNumber([1]) == 0

    # Missing at start
    assert sol.missingNumber([1, 2, 3]) == 0

    print("All tests passed for p04_missing_number.py")
