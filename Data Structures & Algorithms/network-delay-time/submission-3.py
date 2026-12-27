class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        
        from collections import defaultdict
        adj = defaultdict(list)

        for u, v, w in times:
            adj[u].append((v, w))
        
        dist = [ float('inf') ] * (n + 1)
        dist[k] = 0

        import heapq
        nodes = [ (0, k) ]

        while nodes:
            dist_, node = heapq.heappop(nodes)

            for child in adj[node]:
                v, w = child

                if dist_ + w < dist[v]:
                    dist[v] = dist_ + w
                    heapq.heappush(nodes, (dist[v], v))

        return max(dist[1:]) if max(dist[1:]) != float('inf') else -1