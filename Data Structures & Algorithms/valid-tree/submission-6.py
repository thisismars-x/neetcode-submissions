class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        adj = [ [] for _ in range(n) ]
        for a, b in edges:
            adj[a].append(b)
            adj[b].append(a)

        visited = set()
        def _dfs(i: int, parent: int):
            visited.add(i)

            for child in adj[i]:
                if child == parent:
                    continue
                if child in visited:
                    return False

                if not _dfs(child, i):
                    return False

            return True

        return _dfs(0, -1) and len(visited) == n