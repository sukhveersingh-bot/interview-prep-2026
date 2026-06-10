"""LeetCode 226 — Invert Binary Tree."""
from typing import Optional


class TreeNode:
    def __init__(self, val: int = 0, left: Optional["TreeNode"] = None, right: Optional["TreeNode"] = None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        if not root:
            return None
        root.left, root.right = self.invertTree(root.right), self.invertTree(root.left)
        return root


def tree_values(root: Optional[TreeNode]) -> list[int]:
    if not root:
        return []
    return [root.val] + tree_values(root.left) + tree_values(root.right)


if __name__ == "__main__":
    sol = Solution()
    root = TreeNode(4, TreeNode(2, TreeNode(1), TreeNode(3)), TreeNode(7, TreeNode(6), TreeNode(9)))
    inverted = sol.invertTree(root)
    assert tree_values(inverted) == [4, 7, 9, 6, 2, 3, 1]
    assert sol.invertTree(None) is None
    single = TreeNode(1)
    assert sol.invertTree(single).val == 1
    assert sol.invertTree(single).left is None
    print("p08_invert_binary_tree.py: all tests passed")
