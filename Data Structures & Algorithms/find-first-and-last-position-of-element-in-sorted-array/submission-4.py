class Solution:
    def searchRange(self, nums: List[int], target: int) -> List[int]:
        from bisect import bisect_left, bisect_right
        left = bisect_left(nums, target)
        if len(nums) > left:
            left = -1 if nums[left] != target else left
        else:
            left = -1

        if left == -1: return [-1, -1]

        right = bisect_right(nums, target)
        if right > 0: right -= 1
        return [left, right]