class Solution:
    def leastBricks(self, wall: List[List[int]]) -> int:
        # maximize number of gaps
        gaps = {0: 0}

        for w in wall:
            width = 0
            for brick in w[:-1]:
                width += brick
                gaps[width] = 1 + gaps.get(width, 0)

        return len(wall) - max(gaps.values())