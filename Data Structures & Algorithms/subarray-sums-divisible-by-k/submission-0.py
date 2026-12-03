class Solution:
    def subarraysDivByK(self, nums: List[int], k: int) -> int:
        # prefix sum
        from collections import defaultdict
        count = defaultdict(int)
        res = 0
        psum = 0

        count[0] = 1

        for num in nums:
            psum += num
            remain = psum % k

            res += count[remain]
            count[remain] += 1

        return res