class Solution:
    def countUnguarded(self, m: int, n: int, guards: List[List[int]], walls: List[List[int]]) -> int:
        grid = [ [ 0 ] * n for _ in range(m) ]

        for r, c in guards: grid[r][c] = 1 
        for r, c in walls: grid[r][c] = 1 
        for r, c in guards:
            for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                r2, c2 = r + dr, c + dc
                while 0 <= r2 < m and 0 <= c2 < n and grid[r2][c2] != 1:
                    grid[r2][c2] = 2
                    r2 += dr
                    c2 += dc

        return sum(grid[i].count(0) for i in range(m))