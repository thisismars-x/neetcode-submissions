class Solution:
    def numDecodings(self, s: str) -> int:
        
        from functools import cache

        @cache
        def _decode(i: int) -> int:
            if i == len(s):
                return 1

            if s[i] == '0':
                return 0

            number_ways = _decode(i + 1)
            if i + 1 < len(s):
                if 9 <= int(s[i:i+1 + 1]) <= 26:
                    number_ways += _decode(i + 2)

            return number_ways

        return _decode(0)