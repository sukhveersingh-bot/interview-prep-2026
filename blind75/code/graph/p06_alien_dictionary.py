"""LeetCode 269 — Alien Dictionary."""
from collections import deque
from typing import List


class Solution:
    def alienOrder(self, words: List[str]) -> str:
        graph: dict[str, set[str]] = {c: set() for word in words for c in word}
        indegree = {c: 0 for c in graph}

        for i in range(len(words) - 1):
            w1, w2 = words[i], words[i + 1]
            if len(w1) > len(w2) and w1.startswith(w2):
                return ""
            for c1, c2 in zip(w1, w2):
                if c1 != c2:
                    if c2 not in graph[c1]:
                        graph[c1].add(c2)
                        indegree[c2] += 1
                    break

        queue = deque([c for c in indegree if indegree[c] == 0])
        order: list[str] = []
        while queue:
            char = queue.popleft()
            order.append(char)
            for nxt in graph[char]:
                indegree[nxt] -= 1
                if indegree[nxt] == 0:
                    queue.append(nxt)

        if len(order) != len(indegree):
            return ""
        return "".join(order)


if __name__ == "__main__":
    sol = Solution()
    assert sol.alienOrder(["wrt", "wrf", "er", "ett", "rftt"]) == "wertf"
    assert sol.alienOrder(["z", "x"]) == "zx"
    assert sol.alienOrder(["z", "x", "z"]) == ""
    assert sol.alienOrder(["abc", "ab"]) == ""
    print("p06_alien_dictionary.py: all tests passed")
