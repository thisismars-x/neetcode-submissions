class Solution:
    def isInterleave(self, s1: str, s2: str, s3: str) -> bool:

        from functools import cache
        
        @cache
        def _inter(i1: int, i2: int, i3: int) -> bool:
            if i3 == len(s3):
                return i1 == len(s1) and i2 == len(s2)

            if i1 < len(s1) and s1[i1] == s3[i3]:
                if _inter(i1 + 1, i2, i3 + 1):
                    return True
            if i2 < len(s2) and s2[i2] == s3[i3]:
                if _inter(i1, i2 + 1, i3 + 1):
                    return True

            return False

        return _inter(*(0, 0, 0))
        