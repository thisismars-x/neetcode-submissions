class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        
        from functools import cache

        @cache
        def _mcost(i: int) -> int:
            if i >= len(cost):
                return 0

            return min(_mcost(i + 1), _mcost(i + 2)) + cost[i]

        return min(_mcost(0), _mcost(1))