class Solution:
    def solveNQueens(self, n: int) -> List[List[str]]:

        def _is_safe(i: int, j: int, board: list[list[str]]):
            # we only need to check behind though

            # vertical
            i2, j2 = i, j
            while i2 >= 0:
                if board[i2][j2] == 'Q':
                    return False
                i2 -= 1

            # left diagonal
            i2, j2 = i, j
            while i2 >= 0 and j2 >= 0:
                if board[i2][j2] == 'Q':
                    return False
                i2 -= 1
                j2 -= 1

            # right diagonal
            i2, j2 = i, j
            while i2 >= 0 and j2 < n:
                if board[i2][j2] == 'Q':
                    return False
                i2 -= 1
                j2 += 1

            return True

        res = []

        tmp_board = [ [ '.' ] * n for _ in range(n) ]
        from copy import deepcopy

        def _place(row: int):
            if row == n:
                res.append(deepcopy(tmp_board))
                return

            for col in range(n):
                if _is_safe(row, col, tmp_board):
                    tmp_board[row][col] = 'Q' 
                    _place(row + 1)
                    tmp_board[row][col] = '.'

        _place(0)
        _res = []
        for board in res:
            tmp = []
            for row in board:
                tmp.append(''.join(row))
            _res.append(tmp)
        return _res