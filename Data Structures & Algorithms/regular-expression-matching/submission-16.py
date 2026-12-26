class Solution:
    def isMatch(self, s: str, p: str) -> bool:

        from functools import cache

        @cache
        def _is_match(i: int, j: int) -> bool:
            if i == len(s) and j == len(p):
                return True

            if j >= len(p):
                return False

            cont = j + 1 < len(p) and p[j + 1] == '*'
        
            # first handle the possibilityu of cont
            if cont:
                if _is_match(i, j + 2):
                    return True

                while i < len(s) and (s[i] == p[j] or p[j] == '.'):
                    i += 1
                    if _is_match(i, j + 2):
                        return True

            if (i < len(s) and (s[i] == p[j] or p[j] == '.')):
                return _is_match(i + 1, j + 1)
                
            return False

        return _is_match(0, 0)