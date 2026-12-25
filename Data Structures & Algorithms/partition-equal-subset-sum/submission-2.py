class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        total_sum = sum(nums)
        if total_sum & 1: return False
        req_sum = total_sum >> 1

        from functools import cache

        @cache
        def _possible(i: int, s: int) -> bool:
            if s == 0:
                return True

            if s < 0:
                return False

            if i == len(nums):
                return False


            return _possible(i + 1, s) or _possible(i + 1, s - nums[i])

        return _possible(0, req_sum)