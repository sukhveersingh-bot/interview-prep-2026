"""LeetCode 647 — Palindromic Substrings."""


class Solution:
    def countSubstrings(self, s: str) -> int:
        count = 0

        def expand(left: int, right: int) -> int:
            c = 0
            while left >= 0 and right < len(s) and s[left] == s[right]:
                c += 1
                left -= 1
                right += 1
            return c

        for i in range(len(s)):
            count += expand(i, i)
            count += expand(i, i + 1)
        return count


if __name__ == "__main__":
    sol = Solution()
    assert sol.countSubstrings("abc") == 3
    assert sol.countSubstrings("aaa") == 6
    assert sol.countSubstrings("a") == 1
    assert sol.countSubstrings("") == 0
    print("p04_palindromic_substrings.py: all tests passed")
