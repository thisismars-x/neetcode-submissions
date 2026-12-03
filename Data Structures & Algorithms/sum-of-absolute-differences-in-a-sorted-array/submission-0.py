class Solution:
    def getSumAbsoluteDifferences(self, nums: List[int]) -> List[int]:

        left_sum, right_sum = 0, sum(nums)
        res = []

        for i in range(1, len(nums) + 1):
            left_len = i - 1
            right_len = len(nums) - i

            lv = (nums[i - 1] * left_len) - left_sum
            rv = right_sum - (nums[i - 1] * right_len)
            res.append(lv + rv - nums[i - 1])

            left_sum += nums[i - 1]
            right_sum -= nums[i - 1]

        return res
