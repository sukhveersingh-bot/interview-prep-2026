"""LeetCode 76 — Minimum Window Substring."""


class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if not t:
            return ""
        need: dict[str, int] = {}
        for ch in t:
            need[ch] = need.get(ch, 0) + 1
        required = len(need)
        formed = 0
        window: dict[str, int] = {}
        best_len = float("inf")
        best_start = 0
        left = 0
        for right, ch in enumerate(s):
            window[ch] = window.get(ch, 0) + 1
            if ch in need and window[ch] == need[ch]:
                formed += 1
            while formed == required:
                if right - left + 1 < best_len:
                    best_len = right - left + 1
                    best_start = left
                left_ch = s[left]
                window[left_ch] -= 1
                if left_ch in need and window[left_ch] < need[left_ch]:
                    formed -= 1
                left += 1
        return "" if best_len == float("inf") else s[best_start : best_start + best_len]


if __name__ == "__main__":
    sol = Solution()
    assert sol.minWindow("ADOBECODEBANC", "ABC") == "BANC"
    assert sol.minWindow("a", "a") == "a"
    assert sol.minWindow("a", "aa") == ""
    assert sol.minWindow("ab", "b") == "b"
    print("p07_minimum_window_substring.py: all tests passed")
