class Solution:
    def deleteAndEarn(self, nums: List[int]) -> int:
        from collections import Counter

        counter = Counter(nums)

        prev2 = prev1 = 0

        for n in range(1, max(nums) + 1):
            curr = max(
                prev2 + counter[n] * n,
                prev1
            )

            prev2, prev1 = prev1, curr

        return prev1