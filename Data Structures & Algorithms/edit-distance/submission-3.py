class Solution:
    def minDistance(self, word1: str, word2: str) -> int:

        from functools import cache
        
        @cache
        def _edit(i: int, j: int) -> int:

            if i == len(word1):
                return len(word2) - j

            if j == len(word2):
                return len(word1) - i

            if word1[i] == word2[j]:
                dist = _edit(i + 1, j + 1)

            else:
                dist = min(1 + _edit(i + 1, j), 1 + _edit(i + 1, j + 1), 1 + _edit(i, j + 1))

            return dist

        return _edit(0, 0)