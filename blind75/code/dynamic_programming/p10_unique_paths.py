"""LeetCode 62 — Unique Paths."""


class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        row = [1] * n
        for _ in range(1, m):
            for col in range(1, n):
                row[col] += row[col - 1]
        return row[n - 1]


if __name__ == "__main__":
    s = Solution()
    assert s.uniquePaths(3, 7) == 28
    assert s.uniquePaths(3, 2) == 3
    assert s.uniquePaths(1, 1) == 1
    assert s.uniquePaths(1, 10) == 1  # edge: single row
    print("p10_unique_paths: all tests passed")
