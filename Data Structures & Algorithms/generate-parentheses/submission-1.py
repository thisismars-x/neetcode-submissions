class Solution:
    def generateParenthesis(self, n: int) -> List[str]:

        res = []

        def _paren(l: int, r: int, rs: list[str]):
            # how many left parens are open?
            if r == n:
                if l == n:
                    res.append(rs.copy())
                return

            if l < n:
                _paren(l + 1, r, rs + ['('])
            if r < l:
                _paren(l, r + 1, rs + [')'])

        _paren(0, 0, [])

        return [ ''.join(x) for x in res ]