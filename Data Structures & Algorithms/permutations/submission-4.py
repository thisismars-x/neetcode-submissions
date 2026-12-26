class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        res = []

        def _perms(visited: int, ls: list[int]):
            if len(ls) == len(nums):
                res.append(ls.copy())
                return

            for num in nums:
                if num not in visited:
                    visited.add(num)
                    ls.append(num)
                    _perms(visited, ls)
                    ls.pop()
                    visited.remove(num)
        
        _perms(set(), [])
        return res
        