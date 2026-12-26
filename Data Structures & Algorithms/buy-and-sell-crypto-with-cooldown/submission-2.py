class Solution:
    def maxProfit(self, prices: List[int]) -> int:

        from functools import cache

        @cache
        def _profit(i: int, buying: bool) -> int:

            if i >= len(prices):
                return 0
            
            # skip this day
            skipped = _profit(i + 1, buying)
            maxprofit = skipped

            if buying:
                _buying_profit = _profit(i + 1, not buying) - prices[i]
                maxprofit = max(maxprofit, _buying_profit)
            else:
                _selling_profit = prices[i] + _profit(i + 2, not buying)
                maxprofit = max(maxprofit, _selling_profit)

            return maxprofit
        
        return _profit(0, True)