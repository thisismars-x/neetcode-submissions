class Solution:
    def singleNonDuplicate(self, nums: List[int]) -> int:
        l, r = 0, len(nums) - 1

        while l <= r:
            mid = (l + r) // 2

            if mid & 1: mid -= 1

            if mid + 1 == len(nums):
                return nums[mid]

            if nums[mid] == nums[mid + 1]:
                l = mid + 2
            else:
                r = mid - 1


        return nums[l]

        