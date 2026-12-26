class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        
        from functools import cache

        @cache
        def _profit(i: int, buying: bool):
            if i >= len(prices):
                return 0

            skipped = _profit(i + 1, buying)
            res = skipped
            if buying:
                bp = _profit(i + 1, not buying) - prices[i]
                res = max(res, bp)
            else:
                sp = prices[i] + _profit(i + 2, not buying)
                res = max(res, sp)

            return res

        return _profit(0, True)
