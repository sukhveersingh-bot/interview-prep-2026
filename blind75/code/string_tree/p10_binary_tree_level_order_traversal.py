"""LeetCode 102 — Binary Tree Level Order Traversal."""
from typing import List, Optional
from collections import deque


class TreeNode:
    def __init__(self, val: int = 0, left: Optional["TreeNode"] = None, right: Optional["TreeNode"] = None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        if not root:
            return []
        result: list[list[int]] = []
        queue: deque[TreeNode] = deque([root])
        while queue:
            level: list[int] = []
            for _ in range(len(queue)):
                node = queue.popleft()
                level.append(node.val)
                if node.left:
                    queue.append(node.left)
                if node.right:
                    queue.append(node.right)
            result.append(level)
        return result


if __name__ == "__main__":
    sol = Solution()
    root = TreeNode(3, TreeNode(9), TreeNode(20, TreeNode(15), TreeNode(7)))
    assert sol.levelOrder(root) == [[3], [9, 20], [15, 7]]
    assert sol.levelOrder(None) == []
    assert sol.levelOrder(TreeNode(1)) == [[1]]
    assert sol.levelOrder(TreeNode(1, TreeNode(2), None)) == [[1], [2]]
    print("p10_binary_tree_level_order_traversal.py: all tests passed")
