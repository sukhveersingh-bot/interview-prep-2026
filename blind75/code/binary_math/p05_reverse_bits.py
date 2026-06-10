"""LeetCode 190 — Reverse Bits (Easy)"""


class Solution:
    def reverseBits(self, n: int) -> int:
        """Reverse the 32 bits of unsigned integer n."""
        result = 0
        for _ in range(32):
            result = (result << 1) | (n & 1)
            n >>= 1
        return result


if __name__ == "__main__":
    sol = Solution()

    # Example from problem: 43261596 -> 964176192
    assert sol.reverseBits(43261596) == 964176192

    # All zeros
    assert sol.reverseBits(0) == 0

    # Single bit at LSB
    assert sol.reverseBits(1) == 2**31

    # Alternating pattern
    assert sol.reverseBits(0xAAAAAAAA) == 0x55555555

    print("All tests passed for p05_reverse_bits.py")
