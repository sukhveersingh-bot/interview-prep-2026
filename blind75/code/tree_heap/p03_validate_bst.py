"""LeetCode 98 — Validate Binary Search Tree."""
from typing import Optional


class TreeNode:
    def __init__(self, val: int = 0, left: Optional["TreeNode"] = None, right: Optional["TreeNode"] = None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        def validate(node: Optional[TreeNode], low: float, high: float) -> bool:
            if not node:
                return True
            if not (low < node.val < high):
                return False
            return validate(node.left, low, node.val) and validate(node.right, node.val, high)

        return validate(root, float("-inf"), float("inf"))


if __name__ == "__main__":
    sol = Solution()
    valid = TreeNode(2, TreeNode(1), TreeNode(3))
    assert sol.isValidBST(valid) is True
    invalid = TreeNode(5, TreeNode(1), TreeNode(4, TreeNode(3), TreeNode(6)))
    assert sol.isValidBST(invalid) is False
    assert sol.isValidBST(TreeNode(1)) is True
    assert sol.isValidBST(TreeNode(2, TreeNode(2), None)) is False
    print("p03_validate_bst.py: all tests passed")
