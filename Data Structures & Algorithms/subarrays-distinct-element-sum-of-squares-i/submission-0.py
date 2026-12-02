class Solution:
    def sumCounts(self, nums: List[int]) -> int:
        res = 0

        for i in range(len(nums)):
            seen = {nums[i]}
            res += 1
            for j in range(i + 1, len(nums)):
                seen.add(nums[j])
                res += len(seen) ** 2

        return res
