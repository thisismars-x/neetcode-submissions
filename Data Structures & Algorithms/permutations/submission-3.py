class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:

        res = []

        def _perms(ls: list[int], visited: set[int]):

            if len(ls) == len(nums):
                res.append(ls.copy())
                return

            for i in range(len(nums)):
                if i in visited:
                    continue

                visited.add(i)
                _perms(ls + [nums[i]], visited)
                visited.remove(i)

        _perms([], set())
        return res