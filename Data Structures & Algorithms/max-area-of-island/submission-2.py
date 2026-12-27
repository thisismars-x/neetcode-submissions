class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:

        visited = set()

        def _dfs(i: int, j: int) -> int:
            visited.add( (i, j) )
            area = 1

            for di, dj in ( (0, 1), (0, -1), (1, 0), (-1, 0) ):
                i2, j2 = i + di, j + dj

                if 0 <= i2 < len(grid) and 0 <= j2 < len(grid[0]):
                    if grid[i2][j2] and (i2, j2) not in visited:
                        area += _dfs(i2, j2)

            return area

        area = 0
        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j] and (i, j) not in visited:
                    area = max(area, _dfs(i, j))

        return area
        