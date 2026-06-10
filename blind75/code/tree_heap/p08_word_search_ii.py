"""LeetCode 212 — Word Search II."""
from typing import List


class TrieNode:
    def __init__(self):
        self.children: dict[str, TrieNode] = {}
        self.word: str | None = None


class Solution:
    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:
        root = TrieNode()
        for word in words:
            node = root
            for ch in word:
                if ch not in node.children:
                    node.children[ch] = TrieNode()
                node = node.children[ch]
            node.word = word

        rows, cols = len(board), len(board[0])
        result: set[str] = set()

        def dfs(r: int, c: int, node: TrieNode) -> None:
            ch = board[r][c]
            if ch not in node.children:
                return
            next_node = node.children[ch]
            if next_node.word:
                result.add(next_node.word)
            board[r][c] = "#"
            for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                nr, nc = r + dr, c + dc
                if 0 <= nr < rows and 0 <= nc < cols and board[nr][nc] != "#":
                    dfs(nr, nc, next_node)
            board[r][c] = ch

        for r in range(rows):
            for c in range(cols):
                dfs(r, c, root)
        return sorted(result)


if __name__ == "__main__":
    sol = Solution()
    board = [["o", "a", "a", "n"], ["e", "t", "a", "e"], ["i", "h", "k", "r"], ["i", "f", "l", "v"]]
    assert sol.findWords(board, ["oath", "pea", "eat", "rain"]) == ["eat", "oath"]
    assert sol.findWords([["a"]], ["a"]) == ["a"]
    assert sol.findWords([["a"]], ["b"]) == []
    # d is at (1,1); no 4-direction path spells "da" on this board
    assert sol.findWords([["a", "b"], ["c", "d"]], ["ab", "cb", "ad", "bd", "ac", "ca", "da", "bc"]) == sorted(
        ["ab", "ac", "bd", "ca"]
    )
    print("p08_word_search_ii.py: all tests passed")
