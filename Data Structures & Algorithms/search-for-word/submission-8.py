class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:

        def _search(i: int, j: int, w: int, visited: set[tuple[int, int]]) -> bool:
            if w == len(word) - 1:
                return True

            visited.add( (i, j) )

            for di, dj in ((0, 1), (0, -1), (1, 0), (-1, 0)):
                i2, j2 = i + di, j + dj
                if 0 <= i2 < len(board) and 0 <= j2 < len(board[0]):
                    if (i2, j2) not in visited:
                        if board[i2][j2] == word[w + 1]:
                            if _search(i2, j2, w + 1, visited):
                                return True

            visited.remove( (i, j) )

        for i in range(len(board)):
            for j in range(len(board[0])):
                if word[0] == board[i][j]:
                    if _search(i, j, 0, set()):
                        return True

        return False