class Solution:
    def maxCoins(self, nums: List[int]) -> int:

        cache = {}

        def _burst(arr: list[int]) -> int:
            if tuple(arr) in cache:
                return cache[tuple(arr)]
            if not arr:
                return 0

            best = 0

            for i in range(len(arr)):
                left, right = arr[i - 1] if i - 1 >= 0 else 1, arr[i + 1] if i + 1 < len(arr) else 1
                this = left * arr[i] * right
                best = max(best, this + _burst(arr[:i] + arr[i + 1:]))

            cache[tuple(arr)] = best
            return best

        return _burst(nums)