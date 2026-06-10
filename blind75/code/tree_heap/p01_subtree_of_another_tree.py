"""LeetCode 572 — Subtree of Another Tree."""
from typing import Optional


class TreeNode:
    def __init__(self, val: int = 0, left: Optional["TreeNode"] = None, right: Optional["TreeNode"] = None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        def same(a: Optional[TreeNode], b: Optional[TreeNode]) -> bool:
            if not a and not b:
                return True
            if not a or not b or a.val != b.val:
                return False
            return same(a.left, b.left) and same(a.right, b.right)

        if not subRoot:
            return True
        if not root:
            return False
        return same(root, subRoot) or self.isSubtree(root.left, subRoot) or self.isSubtree(root.right, subRoot)


if __name__ == "__main__":
    sol = Solution()
    root = TreeNode(3, TreeNode(4, TreeNode(1), TreeNode(2)), TreeNode(5))
    sub = TreeNode(4, TreeNode(1), TreeNode(2))
    assert sol.isSubtree(root, sub) is True
    sub2 = TreeNode(4, TreeNode(1), TreeNode(2, TreeNode(0), None))
    assert sol.isSubtree(root, sub2) is False
    assert sol.isSubtree(None, TreeNode(1)) is False
    assert sol.isSubtree(TreeNode(1), TreeNode(1)) is True
    print("p01_subtree_of_another_tree.py: all tests passed")
