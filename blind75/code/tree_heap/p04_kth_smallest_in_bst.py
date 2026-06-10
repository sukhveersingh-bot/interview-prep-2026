"""LeetCode 230 — Kth Smallest Element in a BST."""
from typing import Optional


class TreeNode:
    def __init__(self, val: int = 0, left: Optional["TreeNode"] = None, right: Optional["TreeNode"] = None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        stack: list[TreeNode] = []
        curr = root
        while curr or stack:
            while curr:
                stack.append(curr)
                curr = curr.left
            curr = stack.pop()
            k -= 1
            if k == 0:
                return curr.val
            curr = curr.right
        raise ValueError("k out of range")


if __name__ == "__main__":
    sol = Solution()
    root = TreeNode(3, TreeNode(1, None, TreeNode(2)), TreeNode(4))
    assert sol.kthSmallest(root, 1) == 1
    assert sol.kthSmallest(root, 3) == 3
    assert sol.kthSmallest(TreeNode(1), 1) == 1
    root2 = TreeNode(5, TreeNode(3, TreeNode(2), TreeNode(4)), TreeNode(6))
    assert sol.kthSmallest(root2, 2) == 3
    print("p04_kth_smallest_in_bst.py: all tests passed")
