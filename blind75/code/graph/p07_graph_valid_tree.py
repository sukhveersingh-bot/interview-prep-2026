"""LeetCode 261 — Graph Valid Tree."""
from typing import List


class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        if len(edges) != n - 1:
            return False
        parent = list(range(n))

        def find(x: int) -> int:
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        def union(a: int, b: int) -> bool:
            ra, rb = find(a), find(b)
            if ra == rb:
                return False
            parent[ra] = rb
            return True

        for u, v in edges:
            if not union(u, v):
                return False
        return True


if __name__ == "__main__":
    sol = Solution()
    assert sol.validTree(5, [[0, 1], [0, 2], [0, 3], [1, 4]]) is True
    assert sol.validTree(5, [[0, 1], [1, 2], [2, 3], [1, 3], [1, 4]]) is False
    assert sol.validTree(1, []) is True
    assert sol.validTree(2, [[0, 1]]) is True
    print("p07_graph_valid_tree.py: all tests passed")
