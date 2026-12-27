class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:

        adj, indegree = [ [] for _ in range(numCourses) ], [ 0 ] * numCourses
        for u, v in prerequisites:
            adj[u].append(v)
            indegree[v] += 1

        from collections import deque
        d = deque(i for i, n in enumerate(indegree) if n == 0)

        res = []

        while d:
            node = d.popleft()
            res.append(node)

            for child in adj[node]:
                indegree[child] -= 1
                if indegree[child] == 0:
                    d.append(child)

        return res[::-1] if len(res) == numCourses else []
        