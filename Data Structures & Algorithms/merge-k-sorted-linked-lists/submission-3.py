# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        import heapq
        heap = []

        for l in lists:
            while l:
                heapq.heappush(heap, l.val)
                l = l.next

        res = ListNode()
        tmp = res
        while heap:
            node = heapq.heappop(heap)
            tmp.next = ListNode(node)
            tmp = tmp.next

        return res.next
        