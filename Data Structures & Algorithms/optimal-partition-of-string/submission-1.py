class Solution:
    def partitionString(self, s: str) -> int:
        res = 1

        i = 0
        seen = set()
        while i < len(s):
            if s[i] in seen:
                seen.clear()
                res += 1
            else:
                seen.add(s[i])
                i += 1
                
        return res
