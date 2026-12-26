class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        res = [ [ 0 ] * n for _ in range(m) ]
        res[0][0] = 1

        for i in range(m):
            for j in range(n):
                if i - 1 >= 0:
                    res[i][j] += res[i - 1][j]
                if j - 1 >= -0:
                    res[i][j] += res[i][j - 1]
        

        return res[-1][-1]