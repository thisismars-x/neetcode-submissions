class Solution:
    def isMonotonic(self, nums: List[int]) -> bool:
        
        if len(nums) == 1:
            return True

        diff = nums[-1] - nums[0]

        if not diff:
            # all numbers should be the same
            for n in nums[1:]:
                if n != nums[0]:
                    return False
            return True

        increasing = diff > 0

        for i in range(1, len(nums)):
            if increasing:
                if nums[i] - nums[i - 1] >= 0:
                    continue
                else:
                    return False

            else:
                if nums[i] - nums[i - 1] <= 0:
                    continue
                else:
                    return False

        return True