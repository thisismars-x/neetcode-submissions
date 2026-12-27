class Solution:
    def solve(self, board: List[List[str]]) -> None:

        visited = set()

        def _dfs(i: int, j: int):
            if board[i][j] != 'O':
                return
                
            visited.add( (i, j) )

            for di, dj in ( (0, 1), (0, -1), (1, 0), (-1, 0) ):
                i2, j2 = i + di, j + dj

                if 0 <= i2 < len(board) and 0 <= j2 < len(board[0]):
                    if board[i2][j2] == 'O':
                        if (i2, j2) not in visited:
                            _dfs(i2, j2)

        for i in range(len(board)):
            _dfs(i, 0)
            _dfs(i, len(board[0]) - 1)

        for j in range(len(board[0])):
            _dfs(0, j) 
            _dfs(len(board) - 1, j)

        for i in range(len(board)):
            for j in range(len(board[0])):
                if board[i][j] == 'O':
                    if (i, j) in visited: continue
                    board[i][j] = 'X'

        