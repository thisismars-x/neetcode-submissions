class Solution:
    def partition(self, s: str) -> List[List[str]]:
        
        res = []

        def _part(i: int, path: list[str]):
            if i == len(s):
                res.append(path.copy())
                return

            for j in range(i + 1, len(s) + 1):
                word = s[i:j]
                if word == word[::-1]:
                    path.append(word)
                    _part(j, path)
                    path.pop()

        _part(0, [])
        return res