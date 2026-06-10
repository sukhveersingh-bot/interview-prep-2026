"""LeetCode 191 — Number of 1 Bits (Easy)"""


class Solution:
    def hammingWeight(self, n: int) -> int:
        """Count the number of set bits in n."""
        count = 0
        while n:
            n &= n - 1  # clear lowest set bit
            count += 1
        return count


if __name__ == "__main__":
    sol = Solution()

    # Example from problem
    assert sol.hammingWeight(11) == 3  # 1011

    # Single bit
    assert sol.hammingWeight(1) == 1

    # No bits set (edge: zero)
    assert sol.hammingWeight(0) == 0

    # All lower 32 bits set
    assert sol.hammingWeight(0xFFFFFFFF) == 32

    print("All tests passed for p02_number_of_1_bits.py")
