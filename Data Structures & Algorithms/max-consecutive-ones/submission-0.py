class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        curr = res = nums[0]
        for i in range(1, len(nums)):
            if nums[i] == 1:
                if nums[i - 1] == 1:
                    curr += 1
                else:
                    curr = 1
                    
            res = max(curr, res)

        return res
        