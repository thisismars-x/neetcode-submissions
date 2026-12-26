class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:

        candidates.sort()
        res = []

        def _csum(i: int, left: int, ls: list[int]):
            if left == 0:
                res.append(ls.copy())
                return
            if i >= len(candidates) or left < 0:
                return

            # take this number
            ls.append(candidates[i])
            _csum(i + 1, left - candidates[i], ls)
            ls.pop()

            # if you do not take this number do not take its duplicates either
            while i + 1 < len(candidates) and candidates[i + 1] == candidates[i]:
                i += 1

            _csum(i + 1, left, ls)

        _csum(0, target, [])
        return res