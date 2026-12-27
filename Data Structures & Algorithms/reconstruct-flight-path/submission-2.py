class Solution:
    def findItinerary(self, tickets: List[List[str]]) -> List[str]:

        from collections import defaultdict
        d = defaultdict(list)

        for src, dst in tickets:
            d[src].append(dst)

        for k in d:
            d[k].sort(reverse = True)

        res = []
        def _dfs(node: str):
            while d[node]:
                _node = d[node].pop()
                _dfs(_node)
            res.append(node)

        _dfs("JFK")
        return res[::-1]
        