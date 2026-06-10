"""LeetCode 338 — Counting Bits (Easy)"""

from typing import List


class Solution:
    def countBits(self, n: int) -> List[int]:
        """Return bit counts for every number from 0 to n."""
        result = [0] * (n + 1)
        for i in range(1, n + 1):
            result[i] = result[i >> 1] + (i & 1)
        return result


if __name__ == "__main__":
    sol = Solution()

    # Example from problem
    assert sol.countBits(2) == [0, 1, 1]

    # n = 0 edge case
    assert sol.countBits(0) == [0]

    # Larger range
    assert sol.countBits(5) == [0, 1, 1, 2, 1, 2]

    # Powers of two have exactly one bit
    assert sol.countBits(8)[8] == 1

    print("All tests passed for p03_counting_bits.py")
