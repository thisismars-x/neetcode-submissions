class Solution:
    def mergeArrays(self, nums1: List[List[int]], nums2: List[List[int]]) -> List[List[int]]:
        from collections import defaultdict
        d = defaultdict(int)
        for _id, val in nums1: d[_id] += val
        for _id, val in nums2: d[_id] += val
        res = [list(x) for x in d.items()]
        res.sort()
        return res