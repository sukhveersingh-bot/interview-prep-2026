"""LeetCode 371 — Sum of Two Integers (Medium)"""

from typing import List


class Solution:
    def getSum(self, a: int, b: int) -> int:
        """Add two integers without using + or - operators."""
        mask = 0xFFFFFFFF  # 32-bit mask for Python's arbitrary precision ints

        while b != 0:
            carry = (a & b) << 1
            a = (a ^ b) & mask
            b = carry & mask

        # Convert back to signed 32-bit if needed
        return a if a <= 0x7FFFFFFF else ~(a ^ mask)


if __name__ == "__main__":
    sol = Solution()

    # Basic positive addition
    assert sol.getSum(1, 2) == 3

    # Negative + positive
    assert sol.getSum(-2, 3) == 1

    # Both negative
    assert sol.getSum(-1, -1) == -2

    # Edge: zero + zero
    assert sol.getSum(0, 0) == 0

    print("All tests passed for p01_sum_of_two_integers.py")
