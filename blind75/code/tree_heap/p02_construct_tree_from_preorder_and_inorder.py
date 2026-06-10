"""LeetCode 105 — Construct Binary Tree from Preorder and Inorder Traversal."""
from typing import List, Optional


class TreeNode:
    def __init__(self, val: int = 0, left: Optional["TreeNode"] = None, right: Optional["TreeNode"] = None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        index_map = {val: i for i, val in enumerate(inorder)}
        pre_idx = 0

        def helper(left: int, right: int) -> Optional[TreeNode]:
            nonlocal pre_idx
            if left > right:
                return None
            root_val = preorder[pre_idx]
            pre_idx += 1
            root = TreeNode(root_val)
            mid = index_map[root_val]
            root.left = helper(left, mid - 1)
            root.right = helper(mid + 1, right)
            return root

        return helper(0, len(inorder) - 1)


def tree_values(root: Optional[TreeNode]) -> list[int]:
    if not root:
        return []
    return [root.val] + tree_values(root.left) + tree_values(root.right)


if __name__ == "__main__":
    sol = Solution()
    root = sol.buildTree([3, 9, 20, 15, 7], [9, 3, 15, 20, 7])
    assert tree_values(root) == [3, 9, 20, 15, 7]
    assert sol.buildTree([1], [1]).val == 1
    assert tree_values(sol.buildTree([1, 2], [2, 1])) == [1, 2]
    assert tree_values(sol.buildTree([1, 2, 3], [2, 1, 3])) == [1, 2, 3]
    print("p02_construct_tree_from_preorder_and_inorder.py: all tests passed")
