class Solution:
    def minimumIndex(self, nums: List[int]) -> int:
        majority = nums[0]
        count = 1
        # boye moore algorithm
        for num in nums[1:]:
            if num == majority:
                count += 1
            else:
                count -= 1

            if count == 0:
                majority = num
                count = 1

        lc, rc = 0, nums.count(majority)
        for i in range(len(nums)):
            if nums[i] == majority:
                lc += 1
                rc -= 1

            if lc > (i + 1) // 2 and rc > (len(nums) - (i + 1)) // 2:
                return i

        return -1

        # from collections import Counter
        # dom = [(x, y) for x, y in Counter(nums).most_common() if y > len(nums) // 2] # only one element can appear more than n // 2 times (so dumb)
        # if not dom: return -1

        # for d, t in dom:
        #     seen_so_far = 0
        #     for i in range(len(nums)):
        #         if nums[i] == d:
        #             seen_so_far += 1

        #         if seen_so_far > ((i + 1) // 2) and (t - seen_so_far) > (len(nums) - i - 1) // 2:
        #             return i

        # return -1