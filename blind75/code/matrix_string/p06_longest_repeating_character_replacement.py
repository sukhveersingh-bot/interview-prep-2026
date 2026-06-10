"""LeetCode 424 — Longest Repeating Character Replacement."""


class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        count: dict[str, int] = {}
        start = 0
        max_freq = 0
        best = 0
        for end, ch in enumerate(s):
            count[ch] = count.get(ch, 0) + 1
            max_freq = max(max_freq, count[ch])
            while end - start + 1 - max_freq > k:
                count[s[start]] -= 1
                start += 1
            best = max(best, end - start + 1)
        return best


if __name__ == "__main__":
    sol = Solution()
    assert sol.characterReplacement("ABAB", 2) == 4
    assert sol.characterReplacement("AABABBA", 1) == 4
    assert sol.characterReplacement("AAAA", 0) == 4
    assert sol.characterReplacement("A", 1) == 1
    print("p06_longest_repeating_character_replacement.py: all tests passed")
