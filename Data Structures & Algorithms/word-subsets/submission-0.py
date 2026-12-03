class Solution:
    def wordSubsets(self, words1: List[str], words2: List[str]) -> List[str]:
        from collections import Counter
        w1 = [Counter(w) for w in words1]
        w2 = [Counter(w) for w in words2]

        res = []

        i = 0
        for _w1 in w1:
            invalid = False
            for _w2 in w2:
                if (_w2 - _w1):
                    invalid = True
                    break

            if not invalid:
                res.append(words1[i])
            i += 1

        return res