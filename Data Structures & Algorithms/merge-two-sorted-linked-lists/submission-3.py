# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        if not list1 and not list2: return None
        hl1, hl2 = list1, list2
        
        res = ListNode()
        tmp = res
        while hl1 or hl2:
            if hl1 and hl2:
                if hl1.val < hl2.val:
                    tmp.next = ListNode(hl1.val)
                    hl1 = hl1.next
                else:
                    tmp.next = ListNode(hl2.val)
                    hl2 = hl2.next
            elif hl1:
                tmp.next = ListNode(hl1.val)
                hl1 = hl1.next
            else:
                tmp.next = ListNode(hl2.val)
                hl2 = hl2.next
            tmp = tmp.next

        return res.next