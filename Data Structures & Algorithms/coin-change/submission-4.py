class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        
        from functools import cache

        @cache
        def _ways(l: int) -> int:
            if l == 0:
                return 0
            if l < 0:
                return float('inf')
            
            return 1 + min(_ways(l - x) for x in coins)

        n = _ways(amount)
        if n == float('inf'): return -1
        return n