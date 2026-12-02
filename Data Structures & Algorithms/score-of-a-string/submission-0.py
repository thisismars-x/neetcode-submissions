class Solution:
    def scoreOfString(self, s: str) -> int:
        
        res = 0
        for c1, c2 in zip(s, s[1:]):
            res += abs(ord(c1) - ord(c2))

        return res