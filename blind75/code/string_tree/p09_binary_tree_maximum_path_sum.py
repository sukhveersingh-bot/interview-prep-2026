"""LeetCode 124 — Binary Tree Maximum Path Sum."""
from typing import Optional


class TreeNode:
    def __init__(self, val: int = 0, left: Optional["TreeNode"] = None, right: Optional["TreeNode"] = None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        self.best = float("-inf")

        def gain(node: Optional[TreeNode]) -> int:
            if not node:
                return 0
            left = max(gain(node.left), 0)
            right = max(gain(node.right), 0)
            self.best = max(self.best, node.val + left + right)
            return node.val + max(left, right)

        gain(root)
        return self.best


if __name__ == "__main__":
    sol = Solution()
    root = TreeNode(1, TreeNode(2), TreeNode(3))
    assert sol.maxPathSum(root) == 6
    root2 = TreeNode(-10, TreeNode(9), TreeNode(20, TreeNode(15), TreeNode(7)))
    assert sol.maxPathSum(root2) == 42
    assert sol.maxPathSum(TreeNode(-3)) == -3
    assert sol.maxPathSum(TreeNode(2, TreeNode(-1), None)) == 2
    print("p09_binary_tree_maximum_path_sum.py: all tests passed")
