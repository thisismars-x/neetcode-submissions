class Solution:
    def longestIncreasingPath(self, matrix: List[List[int]]) -> int:

        from functools import cache

        @cache
        def _lip(i: int, j: int) -> int:

            maxlip = 1
            for di, dj in ( (0, 1), (0, -1), (1, 0), (-1, 0) ):
                i2, j2 = i + di, j + dj
                if 0 <= i2 < len(matrix) and 0 <= j2 < len(matrix[0]):
                    if matrix[i2][j2] > matrix[i][j]:
                        lip = 1 + _lip(i2, j2)
                        maxlip = max(maxlip, lip)

            return maxlip

        maxlip = 1
        for i in range(len(matrix)):
            for j in range(len(matrix[0])):
                maxlip = max(maxlip, _lip(i, j))

        return maxlip