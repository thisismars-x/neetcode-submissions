class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        grid = [ [ 0 ] * n for _ in range(m) ]
        grid[0][0] = 1

        for i in range(m):
            for j in range(n):
                grid[i][j] += (grid[i - 1][j] if i > 0 else 0) + (grid[i][j - 1] if j > 0 else 0)

        return grid[-1][-1]

        