class Solution:
    def rob(self, nums: List[int]) -> int:
        if len(nums) == 1:
            return nums[0]

        from functools import cache

        @cache
        def _maxrob(i: int, robbed_first: bool) -> int:

            if i >= len(nums):
                return 0

            if i == len(nums) - 1 and robbed_first:
                return 0

            return max(nums[i] + _maxrob(i + 2, robbed_first), _maxrob(i + 1, robbed_first))

        return max(_maxrob(0, True), _maxrob(1, False))