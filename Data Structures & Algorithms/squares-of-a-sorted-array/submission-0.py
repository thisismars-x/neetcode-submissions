class Solution:
    def sortedSquares(self, nums: List[int]) -> List[int]:
        nums.sort(key = lambda x: abs(x)) 
        return [n**2 for n in nums]