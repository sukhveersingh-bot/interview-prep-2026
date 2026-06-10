"""LeetCode 235 — Lowest Common Ancestor of a Binary Search Tree."""
from typing import Optional


class TreeNode:
    def __init__(self, val: int = 0, left: Optional["TreeNode"] = None, right: Optional["TreeNode"] = None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        while root:
            if p.val < root.val and q.val < root.val:
                root = root.left
            elif p.val > root.val and q.val > root.val:
                root = root.right
            else:
                return root
        raise ValueError("nodes not found")


if __name__ == "__main__":
    sol = Solution()
    root = TreeNode(6, TreeNode(2, TreeNode(0), TreeNode(4, TreeNode(3), TreeNode(5))), TreeNode(8, TreeNode(7), TreeNode(9)))
    p = root.left
    q = root.right
    assert sol.lowestCommonAncestor(root, p, q).val == 6
    assert sol.lowestCommonAncestor(root, p, p.left).val == 2
    assert sol.lowestCommonAncestor(root, p.right, p.right.right).val == 4
    assert sol.lowestCommonAncestor(root, root.left.left, root.left.right.left).val == 2
    print("p05_lowest_common_ancestor_of_bst.py: all tests passed")
