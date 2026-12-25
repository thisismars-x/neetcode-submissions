class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        
        ans = cmx = cmi = nums[0]
        for num in nums[1:]:
            candidates = (num, num * cmx, num * cmi) # because negative num can flip
            cmx = max(candidates)
            cmi = min(candidates)
            ans = max(ans, cmx)

        return ans