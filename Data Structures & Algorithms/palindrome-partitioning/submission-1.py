class Solution:
    def partition(self, s: str) -> List[List[str]]:
        
        res, path = [], []

        def _backtrack(i: int):
            if i == len(s):
                res.append(path.copy())
                return

            for j in range(i + 1, len(s) + 1):
                some_str = s[i:j]
                if some_str == some_str[::-1]:
                    path.append(some_str)
                    _backtrack(j)
                    path.pop()

        _backtrack(0)
        return res