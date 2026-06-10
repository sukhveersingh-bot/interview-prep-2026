"""LeetCode 323 — Number of Connected Components in an Undirected Graph."""
from typing import List


class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        parent = list(range(n))

        def find(x: int) -> int:
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        def union(a: int, b: int) -> None:
            ra, rb = find(a), find(b)
            if ra != rb:
                parent[ra] = rb

        for u, v in edges:
            union(u, v)
        return len({find(i) for i in range(n)})


if __name__ == "__main__":
    sol = Solution()
    assert sol.countComponents(5, [[0, 1], [1, 2], [3, 4]]) == 2
    assert sol.countComponents(5, [[0, 1], [1, 2], [2, 3], [3, 4]]) == 1
    assert sol.countComponents(1, []) == 1
    assert sol.countComponents(3, []) == 3
    print("p08_number_of_connected_components.py: all tests passed")
