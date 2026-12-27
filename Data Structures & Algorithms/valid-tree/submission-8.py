class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        
        if len(edges) != n - 1:
            return False


        pars = list(range(n))
        rank = [ 0 ] * n

        def find(a: int) -> int:
            while pars[a] != a:
                pars[a] = pars[pars[a]]
                a = pars[a]
            return a

        def union(a: int, b: int) -> bool:
            ra, rb = find(a), find(b)
            if ra == rb:
                return False

            if rank[ra] > rank[rb]:
                pars[rb] = ra
                rank[ra] += rank[rb]
            else:
                pars[ra] = rb
                rank[rb] += rank[ra]

            return True

        for a, b in edges:
            if not union(a, b):
                return False

        return True
        