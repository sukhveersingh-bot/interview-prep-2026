"""LeetCode 91 — Decode Ways."""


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


if __name__ == "__main__":
    s = Solution()
    assert s.numDecodings("12") == 2
    assert s.numDecodings("226") == 3
    assert s.numDecodings("06") == 0
    assert s.numDecodings("10") == 1  # edge: valid two-digit only
    print("p09_decode_ways: all tests passed")
