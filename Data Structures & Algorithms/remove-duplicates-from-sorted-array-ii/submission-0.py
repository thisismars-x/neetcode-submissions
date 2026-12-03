class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        l = r = 0

        while r < len(nums):
            nsame = 1
            while r + 1 < len(nums) and nums[r] == nums[r + 1]:
                nsame += 1
                r += 1

            for i in range(min(nsame, 2)):
                nums[l] = nums[r]
                l += 1

            r += 1

        return l