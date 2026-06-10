"""LeetCode 133 — Clone Graph."""
from typing import Optional


class Node:
    def __init__(self, val: int = 0, neighbors: Optional[list["Node"]] = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []


class Solution:
    def cloneGraph(self, node: Optional[Node]) -> Optional[Node]:
        if not node:
            return None
        clones: dict[Node, Node] = {}

        def dfs(original: Node) -> Node:
            if original in clones:
                return clones[original]
            copy = Node(original.val)
            clones[original] = copy
            for neighbor in original.neighbors:
                copy.neighbors.append(dfs(neighbor))
            return copy

        return dfs(node)


if __name__ == "__main__":
    sol = Solution()
    n1 = Node(1)
    n2 = Node(2)
    n1.neighbors = [n2]
    n2.neighbors = [n1]
    cloned = sol.cloneGraph(n1)
    assert cloned is not n1
    assert cloned.val == 1
    assert len(cloned.neighbors) == 1
    assert cloned.neighbors[0].val == 2
    assert cloned.neighbors[0].neighbors[0] is cloned
    assert sol.cloneGraph(None) is None
    single = Node(7)
    c_single = sol.cloneGraph(single)
    assert c_single.val == 7 and c_single.neighbors == []
    print("p01_clone_graph.py: all tests passed")
