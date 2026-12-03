class Solution:
    def minimumIndex(self, nums: List[int]) -> int:
        from collections import Counter
        dom = [(x, y) for x, y in Counter(nums).most_common() if y > len(nums) // 2]
        if not dom: return -1

        for d, t in dom:

            seen_so_far = 0
            for i in range(len(nums)):
                if nums[i] == d:
                    seen_so_far += 1

                if seen_so_far > ((i + 1) // 2) and (t - seen_so_far) > (len(nums) - i - 1) // 2:
                    return i

        return -1

        