class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        
        from collections import deque
        rotting = deque()
        fresh = set()

        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j] == 2:
                    rotting.append( (i, j) )
                elif grid[i][j] == 1:
                    fresh.add( (i, j) )

        total_minutes = 0

        while rotting:
            # lets see where i can reach using multisource bfs
            if not fresh:
                break

            l = len(rotting)

            for _ in range(l):
                i, j = rotting.popleft()

                for di, dj in ( (1, 0), (-1, 0), (0, 1), (0, -1) ):
                    i2, j2 = i + di, j + dj

                    if 0 <= i2 < len(grid) and 0 <= j2 < len(grid[0]):
                        if (i2, j2) in fresh:
                            fresh.remove((i2, j2))
                            grid[i2][j2] == -1
                            rotting.append( (i2, j2) )

            total_minutes += 1

        return total_minutes if not fresh else -1