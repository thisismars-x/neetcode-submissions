class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        
        # when performing a dfs which cell includes both cells adjacent to pacific and atlantic ocean
        def _dfs(i: int, j: int, visited: set[tuple[int, int]]):
            visited.add( (i, j) )

            for di, dj in ( (0, 1), (0, -1), (1, 0), (-1, 0) ):
                i2, j2 = i + di, j + dj

                if 0 <= i2 < len(heights) and 0 <= j2 < len(heights[0]):
                    if heights[i2][j2] >= heights[i][j] and (i2, j2) not in visited:
                        _dfs(i2, j2, visited)


        pac, atl = set(), set()
        for i in range(len(heights)):
            _dfs(i, len(heights[0]) - 1, atl)
            _dfs(i, 0, pac)

        for i in range(len(heights[0])):
            _dfs(len(heights) - 1, i, atl)
            _dfs(0, i, pac)

        return list(pac & atl)