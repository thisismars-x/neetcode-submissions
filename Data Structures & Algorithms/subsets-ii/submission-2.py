class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        res = set()

        def _subs(i: int, ls: list[int]):
            if i == len(nums):
                res.add(tuple(ls))
                return

            # take this number
            ls.append(nums[i])
            _subs(i + 1, ls)
            ls.pop()
            
            # remove this number
            while i + 1 < len(nums) and nums[i + 1] == nums[i]:
                i += 1
            _subs(i + 1, ls)

        _subs(0, [])
        return [ list(x) for x in res ]