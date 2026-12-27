class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
 
        class DSU:
            def __init__(self, n: int):
                self.pars = list(range(n))
                self.rank = [ 0 ] * n

            def find(self, a: int):
                while self.pars[a] != a:
                    self.pars[a] = self.pars[self.pars[a]]
                    a = self.pars[a]
                return a

            def union(self, a: int, b: int) -> bool:
                ra, rb = self.find(a), self.find(b)
                if ra == rb:
                    return False

                if self.rank[ra] > self.rank[rb]:
                    self.rank[ra] += self.rank[rb]
                    self.pars[rb] = ra
                else:
                    self.rank[rb] += self.rank[ra]
                    self.pars[ra] = rb

                return True

        uf = DSU(len(edges))
        for a, b in edges:
            if not uf.union(a - 1, b - 1):
                return [a, b]

        return []