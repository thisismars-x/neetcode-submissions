class Solution:
    def isInterleave(self, s1: str, s2: str, s3: str) -> bool:

        from functools import cache
        
        @cache
        def _is_interleaving(i: int, j: int, k: int) -> bool:
            if k == len(s3):
                return i == len(s1) and j == len(s2)

            if i < len(s1) and s1[i] == s3[k]:
                if _is_interleaving(i + 1, j, k + 1):
                    return True

            if j < len(s2) and s2[j] == s3[k]:
                if _is_interleaving(i, j + 1 ,k + 1):
                    return True

            return False

        return _is_interleaving(0, 0, 0)