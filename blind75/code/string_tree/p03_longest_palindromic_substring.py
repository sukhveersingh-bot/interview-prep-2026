"""LeetCode 5 — Longest Palindromic Substring."""


class Solution:
    def longestPalindrome(self, s: str) -> str:
        if not s:
            return ""

        def expand(left: int, right: int) -> tuple[int, int]:
            while left >= 0 and right < len(s) and s[left] == s[right]:
                left -= 1
                right += 1
            return left + 1, right - 1

        best_start, best_end = 0, 0
        for i in range(len(s)):
            l1, r1 = expand(i, i)
            l2, r2 = expand(i, i + 1)
            if r1 - l1 > best_end - best_start:
                best_start, best_end = l1, r1
            if r2 - l2 > best_end - best_start:
                best_start, best_end = l2, r2
        return s[best_start : best_end + 1]


if __name__ == "__main__":
    sol = Solution()
    assert sol.longestPalindrome("babad") in ("bab", "aba")
    assert sol.longestPalindrome("cbbd") == "bb"
    assert sol.longestPalindrome("a") == "a"
    assert sol.longestPalindrome("") == ""
    print("p03_longest_palindromic_substring.py: all tests passed")
