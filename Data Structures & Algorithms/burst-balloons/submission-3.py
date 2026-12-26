class Solution:
    def maxCoins(self, nums: List[int]) -> int:

        table = {}
        def _max_coins(curr: list[int]) -> int:
            if not curr: return 0
            if tuple(curr) in table: return table[tuple(curr)]

            best = 0
            for i in range(len(curr)):
                left, right = curr[i - 1] if i - 1 >= 0 else 1, curr[i + 1] if i + 1 < len(curr) else 1
                coins = left * curr[i] * right
                best = max(best, coins + _max_coins(curr[:i] + curr[i + 1:]))
            table[tuple(curr)] = best
            return best

        return _max_coins(nums)
