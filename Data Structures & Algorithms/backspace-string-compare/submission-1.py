class Solution:
    def backspaceCompare(self, s: str, t: str) -> bool:
        s, t = list(s), list(t)
        s2, t2 = [], []

        i = 0
        while i < len(s):
            if s[i] == '#':
                if s2: s2.pop()
            else:
                s2.append(s[i])

            i += 1

        i = 0
        while i < len(t):
            if t[i] == '#':
                if t2: t2.pop()
            else:
                t2.append(t[i])
            i += 1

        return ''.join(s2) == ''.join(t2)
