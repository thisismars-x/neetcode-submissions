class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:
        
        from functools import cache

        @cache
        def _target(i: int, curr: int) -> int:
            if i >= len(nums) and curr != target:
                return 0

            if i == len(nums):
                if curr == target:
                    return 1
                else:
                    return 0

            return _target(i + 1, curr - nums[i]) + _target(i + 1, curr + nums[i])

        return _target(0, 0)