class Solution:
    def climbStairs(self, n: int) -> int:
        
        from functools import cache

        @cache
        def _nways(i: int):
            if i > n:
                return 0
            if i == n:
                return 1

            return _nways(i + 1) + _nways(i + 2)

        return _nways(0)