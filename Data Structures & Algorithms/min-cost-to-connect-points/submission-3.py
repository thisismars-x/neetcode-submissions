class Solution:
    def minCostConnectPoints(self, points: List[List[int]]) -> int:
        n = len(points)
        parents = list(range(n))
        rank = [ 1 ] * n

        nc = 0

        def find(a: int) -> int:
            while a != parents[a]:
                parents[a] = parents[parents[a]]
                a = parents[a]
            return a

        def union(a: int, b: int) -> bool:
            nonlocal nc
            ra, rb = find(a), find(b)
            if ra == rb:
                return False

            if rank[ra] < rank[rb]:
                ra, rb = rb, ra

            parents[rb] = parents[ra]
            rank[ra] += rank[rb]
            nc += 1
            return True

        edges = []
        for i in range(n):
            x1, y1 = points[i]
            for j in range(i, n):
                x2, y2 = points[j]
                edges.append( (abs(x2 - x1) + abs(y2 - y1), i, j) )

        edges.sort()
        mst = 0

        for d, i, j in edges:
            if nc == n:
                break
            if union(i, j):
                mst += d

        return mst