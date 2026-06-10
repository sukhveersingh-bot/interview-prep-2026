"""LeetCode 297 — Serialize and Deserialize Binary Tree."""
from typing import Optional


class TreeNode:
    def __init__(self, val: int = 0, left: Optional["TreeNode"] = None, right: Optional["TreeNode"] = None):
        self.val = val
        self.left = left
        self.right = right


class Codec:
    def serialize(self, root: Optional[TreeNode]) -> str:
        parts: list[str] = []

        def dfs(node: Optional[TreeNode]) -> None:
            if not node:
                parts.append("N")
                return
            parts.append(str(node.val))
            dfs(node.left)
            dfs(node.right)

        dfs(root)
        return ",".join(parts)

    def deserialize(self, data: str) -> Optional[TreeNode]:
        values = iter(data.split(","))

        def dfs() -> Optional[TreeNode]:
            val = next(values)
            if val == "N":
                return None
            node = TreeNode(int(val))
            node.left = dfs()
            node.right = dfs()
            return node

        return dfs()


def tree_values(root: Optional[TreeNode]) -> list[int]:
    if not root:
        return []
    return [root.val] + tree_values(root.left) + tree_values(root.right)


if __name__ == "__main__":
    codec = Codec()
    root = TreeNode(1, TreeNode(2), TreeNode(3, TreeNode(4), TreeNode(5)))
    restored = codec.deserialize(codec.serialize(root))
    assert tree_values(restored) == [1, 2, 3, 4, 5]
    assert codec.deserialize(codec.serialize(None)) is None
    single = TreeNode(7)
    assert tree_values(codec.deserialize(codec.serialize(single))) == [7]
    left_only = TreeNode(1, TreeNode(2), None)
    assert tree_values(codec.deserialize(codec.serialize(left_only))) == [1, 2]
    print("p11_serialize_and_deserialize_binary_tree.py: all tests passed")
