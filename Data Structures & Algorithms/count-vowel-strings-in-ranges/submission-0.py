class Solution:
    def vowelStrings(self, words: List[str], queries: List[List[int]]) -> List[int]:
        # prefix question
        vc = []
        vowels = set("aeiou")
        for word in words:
            if word[-1] in vowels and word[0] in vowels:
                if not vc: vc.append(1)
                else: vc.append(vc[-1] + 1)
            else:
                if not vc: vc.append(0)
                else: vc.append(vc[-1])

        return [ vc[y] - (vc[x - 1] if x - 1 >= 0 else 0) for x, y in queries ]

        