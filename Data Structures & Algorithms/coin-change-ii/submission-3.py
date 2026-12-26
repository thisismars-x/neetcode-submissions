class Solution:
    def change(self, amount: int, coins: List[int]) -> int:

        from functools import cache

        @cache
        def _change(i: int, left: int) -> int:
            if left < 0 or i >= len(coins):
                return 0
            if left == 0:
                return 1

            # either take this coin
            ways = _change(i, left - coins[i])
            # or do not take this coin
            ways += _change(i + 1, left)

            return ways

        return _change(0, amount)
        