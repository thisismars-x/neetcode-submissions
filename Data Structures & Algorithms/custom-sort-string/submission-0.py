class Solution:
    def customSortString(self, order: str, s: str) -> str:
        from string import ascii_lowercase
        order = order + ascii_lowercase
        bs = list(s)
        bs.sort(key = lambda x: order.index(x))
        return ''.join(bs)