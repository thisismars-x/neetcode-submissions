class Solution:
    def minDistance(self, word1: str, word2: str) -> int:
        
        from functools import cache

        @cache
        def _edit(i1: int, i2: int) -> int:
            if i1 == len(word1):
                return len(word2) - i2

            if i2 == len(word2):
                return len(word1) - i1

            if word1[i1] == word2[i2]:
                return _edit(i1 + 1, i2 + 1)
            else:
                return 1 + min(_edit(i1 + 1, i2), _edit(i1 + 1, i2 + 1), _edit(i1, i2 + 1))

        return _edit(0, 0)