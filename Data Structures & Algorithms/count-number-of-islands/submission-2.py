class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        
        visited = set()

        def _dfs(x: int, y: int):
            visited.add( (x, y) )

            for di, dj in ( (0, 1), (0, -1), (1, 0), (-1, 0) ):
                x2, y2 = x + di, y + dj

                if 0 <= x2 < len(grid) and 0 <= y2 < len(grid[0]):
                    if grid[x2][y2] == '1' and (x2, y2) not in visited:
                        _dfs(x2, y2)

        
        ni = 0
        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j] == '1' and (i, j) not in visited:
                    _dfs(i, j)
                    ni += 1

        return ni