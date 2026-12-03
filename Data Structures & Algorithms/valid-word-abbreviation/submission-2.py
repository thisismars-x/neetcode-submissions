class Solution:
    def validWordAbbreviation(self, word: str, abbr: str) -> bool:
        i = j = 0
        n, m = len(word), len(abbr)

        while i < m and j < n:
            # if in abbr you reach any digit
            if abbr[i].isdigit():
                if i + 1 < m:
                    if abbr[i:i+1+1].isdigit():
                        j += int(abbr[i:i+1+1])
                        i += 2
                    else:
                        j += int(abbr[i])
                        i += 1
                else:
                    j += int(abbr[i])
                    i += 1
            else:
                if not abbr[i] == word[j]:
                    return False

                i += 1
                j += 1

        return j == n and i == m
