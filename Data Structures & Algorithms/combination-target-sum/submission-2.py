class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        res = set()

        def _csum(i: int, left: int, ls: list[int]):
            if i >= len(nums):
                return
            if left < 0:
                return
            if left == 0:
                res.add(tuple(ls))

            _csum(i, left - nums[i], ls[:] + [nums[i]])
            _csum(i + 1, left, ls[:])

        _csum(0, target, [])
        return [ list(x) for x in res ]