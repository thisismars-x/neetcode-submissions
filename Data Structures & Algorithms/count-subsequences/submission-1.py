class Solution:
    def numDistinct(self, s: str, t: str) -> int:
        
        from functools import cache

        @cache
        def _ways(i: int, j: int) -> int:
            if j == len(t):
                return 1
            if i == len(s):
                return 0

            nways = 0
            if s[i] == t[j]:
                nways += _ways(i + 1, j + 1)
            nways += _ways(i + 1, j)
            return nways

        return _ways(0, 0)