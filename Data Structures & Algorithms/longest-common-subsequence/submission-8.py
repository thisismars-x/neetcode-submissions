class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:

        if len(text1) > len(text2):
            text1, text2 = text2, text1

        n1, n2 = len(text1), len(text2)

        grid = [ [ 0 ] * n2 for _ in range(n1) ]

        for i in range(n1):
            for j in range(n2):
                if text1[i] == text2[j]:
                    if i > 0 and j > 0:
                        grid[i][j] = grid[i - 1][j - 1]
                    grid[i][j] += 1
                else:
                    if i > 0:
                        grid[i][j] = grid[i - 1][j]
                    if j > 0:
                        grid[i][j] = max(grid[i][j], grid[i][j - 1])
                

        return grid[-1][-1]