"""LeetCode 104 — Maximum Depth of Binary Tree."""
from typing import Optional


class TreeNode:
    def __init__(self, val: int = 0, left: Optional["TreeNode"] = None, right: Optional["TreeNode"] = None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        if not root:
            return 0
        return 1 + max(self.maxDepth(root.left), self.maxDepth(root.right))


if __name__ == "__main__":
    sol = Solution()
    root = TreeNode(3, TreeNode(9), TreeNode(20, TreeNode(15), TreeNode(7)))
    assert sol.maxDepth(root) == 3
    assert sol.maxDepth(TreeNode(1)) == 1
    assert sol.maxDepth(None) == 0
    assert sol.maxDepth(TreeNode(1, TreeNode(2), None)) == 2
    print("p06_maximum_depth_of_binary_tree.py: all tests passed")
