class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        total_sum = sum(nums)
        if total_sum & 1: return False
        req_sum = total_sum >> 1

        cache = {}

        def _possible(i: int, s: int) -> bool:
            if (i, s) in cache:
                return cache[(i, s)]
            if s == 0:
                return True

            if s < 0:
                return False

            if i == len(nums):
                return False


            cache[(i, s)] = _possible(i + 1, s) or _possible(i + 1, s - nums[i])
            return cache[(i, s)]

        return _possible(0, req_sum)