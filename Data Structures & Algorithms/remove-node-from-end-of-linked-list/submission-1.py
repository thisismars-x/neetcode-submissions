# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        if not head: return head
        tmp = head
        size = 0

        while tmp:
            size += 1
            tmp = tmp.next

        left = size - n - 1
        tmp = head

        if left < 0: return tmp.next

        for _ in range(left): tmp = tmp.next

        tmp.next = tmp.next.next
        return head

        