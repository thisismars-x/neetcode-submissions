class Solution:
    def longestPalindrome(self, s: str) -> str:

        def _palindrome_index(l: int, r: int) -> tuple[int, int]:
            while l >= 0 and r < len(s) and s[l] == s[r]:
                l -= 1
                r += 1
            return l + 1, r - 1

        maxlen = 1
        li, ri = 0, 0

        for i in range(len(s)):
            _li, _ri = _palindrome_index(i, i)
            if _ri - _li + 1 > maxlen:
                maxlen = (_ri - _li + 1)
                li, ri = _li, _ri

            if i + 1 < len(s):
                if s[i] == s[i + 1]:
                    _li, _ri = _palindrome_index(i, i + 1)
                    if _ri - _li + 1 > maxlen:
                        maxlen = (_ri - _li + 1)
                        li, ri = _li, _ri

        return s[li:ri + 1]

        