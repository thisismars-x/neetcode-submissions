class Solution:
    def findPeakElement(self, nums: List[int]) -> int:

        res = nums[0]
        pos = 0

        for i in range(1, len(nums)):
            if i + 1 == len(nums):
                last = -float('inf')
            else:
                last = nums[i + 1]
            if nums[i] > nums[i - 1] and nums[i] > last:
                if nums[i] > res:
                    res = nums[i]
                    pos = i
        
        
        return pos