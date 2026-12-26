class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:

        from functools import cache
        @cache
        def _ways(i: int, total: int) -> int:
            if i == len(nums):
                return int(total == target)

            return _ways(i + 1, total + nums[i]) + _ways(i + 1, total - nums[i])

        return _ways(0, 0)
            
        