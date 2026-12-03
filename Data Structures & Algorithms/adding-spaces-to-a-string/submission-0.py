class Solution:
    def addSpaces(self, s: str, spaces: List[int]) -> str:
        spaces.sort()
        res = []

        i = 0
        for space in spaces:
            res.append(s[i:space] + " ")
            i = space

        if i < len(s):
            res.append(s[i:])

        return ''.join(res)