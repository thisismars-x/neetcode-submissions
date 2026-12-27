class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        
        adj = [ [] for _ in range(n) ] 
        for a, b in edges:
            adj[a].append(b)
            adj[b].append(a)

        
        visited = set()

        def _dfs(i: int):
            visited.add(i)

            for child in adj[i]:
                if child not in visited:
                    _dfs(child)

        cc = 0
        for i in range(n):
            if i not in visited:
                cc += 1
                _dfs(i)

        return cc