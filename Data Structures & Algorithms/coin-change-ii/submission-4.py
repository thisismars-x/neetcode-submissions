class Solution:
    def change(self, amount: int, coins: List[int]) -> int:

        from functools import cache

        @cache
        def _ways(i: int, left: int):
            if i == len(coins):
                return int(left == 0)

            if left < 0:
                return 0

            ways = _ways(i + 1, left)
            ways += _ways(i, left - coins[i])

            return ways

        return _ways(0, amount)

        