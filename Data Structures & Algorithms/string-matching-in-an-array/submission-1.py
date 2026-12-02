class Solution:
    def stringMatching(self, words: List[str]) -> List[str]:
        res = set()

        for i in range(len(words)):
            for j in range(len(words)):
                if i == j: continue

                if len(words[j].split(words[i])) > 1:
                    res.add(words[i])

        return list(res)