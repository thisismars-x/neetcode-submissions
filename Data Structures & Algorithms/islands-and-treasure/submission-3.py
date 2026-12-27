class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        from collections import deque
        treasure = deque()
        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j] == 0:
                    treasure.append( (i, j) )

        while treasure:
            l = len(treasure)

            for _ in range(l):
                i, j = treasure.popleft()

                for di, dj in ( (0, 1), (0, -1), (1, 0), (-1, 0) ):
                    i2, j2 = i + di, j + dj

                    if 0 <= i2 < len(grid) and 0 <= j2 < len(grid[0]):
                        if grid[i2][j2] == (1 << 31) - 1:
                            grid[i2][j2] = grid[i][j] + 1
                            treasure.append((i2, j2))