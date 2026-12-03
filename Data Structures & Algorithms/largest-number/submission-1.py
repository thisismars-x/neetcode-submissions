class Solution:
    def largestNumber(self, nums: List[int]) -> str:
        def comparator(s: int, t: int) -> int:
            if int(str(s) + str(t)) > int(str(t) + str(s)):
                return -1
            else:
                return 1

            
        from functools import cmp_to_key
        nums.sort(key = cmp_to_key(comparator))
        return str(int(''.join(str(x) for x in nums)))