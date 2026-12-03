class Solution:
    def areSentencesSimilar(self, sentence1: str, sentence2: str) -> bool:
        s1, s2 = sentence1.split(), sentence2.split()
        l = 0

        if len(s1) < len(s2): s1, s2 = s2, s1

        while l < len(s2) and s1[l] == s2[l]:
            l += 1

        r = 0
        while r < len(s2) - l and s1[-1 - r] == s2[-1 - r]:
            r += 1

        return l + r == len(s2)