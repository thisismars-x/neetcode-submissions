# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        if not (l1 or l2): return None

        res = ListNode()

        carry = 0
        tmp = res

        hl1, hl2 = l1, l2

        while hl1 or hl2 or carry:
            value = carry

            if hl1:
                value += hl1.val
                hl1 = hl1.next

            if hl2:
                value += hl2.val
                hl2 = hl2.next

            carry = value // 10
            value = value % 10

            tmp.next = ListNode(value)
            tmp = tmp.next

        return res.next