"""LeetCode 49 — Group Anagrams."""
from typing import List
from collections import defaultdict


class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        groups: dict[tuple[int, ...], list[str]] = defaultdict(list)
        for word in strs:
            key = tuple(sorted(word))
            groups[key].append(word)
        return list(groups.values())


if __name__ == "__main__":
    sol = Solution()
    result = sol.groupAnagrams(["eat", "tea", "tan", "ate", "nat", "bat"])
    normalized = sorted(sorted(group) for group in result)
    assert normalized == [["ate", "eat", "tea"], ["bat"], ["nat", "tan"]]
    assert sol.groupAnagrams([""]) == [[""]]
    assert sol.groupAnagrams(["a"]) == [["a"]]
    assert sol.groupAnagrams([]) == []
    print("p09_group_anagrams.py: all tests passed")
