class Solution:
    def rob(self, nums: List[int]) -> int:

        from functools import cache

        @cache
        def _maxrob(i: int) -> int:
            if i >= len(nums):
                return 0

            return max(nums[i] + _maxrob(i + 2), _maxrob(i + 1))

        return _maxrob(0)