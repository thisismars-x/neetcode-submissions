class Solution:
    def minimumTotal(self, triangle: List[List[int]]) -> int:
        n = len(triangle)
               
        from functools import cache

        @cache
        def _mt(i: int, j: int) -> int:
            if i == n: return 0
            return triangle[i][j] + min(_mt(i + 1, j), _mt(i + 1, j + 1))

        return _mt(0, 0)
        