class Solution:
    def checkSubarraySum(self, nums: List[int], k: int) -> bool:
        remainder = {0: -1}

        psum = 0
        for i in range(len(nums)):
            psum += nums[i]
            rem = psum % k

            if rem in remainder:
                if i - remainder[rem] >= 2:
                    return True

            else: remainder[rem] = i

        return False