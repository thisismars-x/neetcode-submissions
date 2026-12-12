# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseBetween(self, head: Optional[ListNode], left: int, right: int) -> Optional[ListNode]:
        if not head: return None

        head = ListNode(-1, head)

        tail = head 
        for _ in range(left - 1): tail = tail.next
        next_to_tail = tail.next
        curr = tail.next
        prev = None

        for _ in range(right - left + 1):
            after_curr = curr.next
            curr.next = prev
            prev, curr = curr, after_curr

        tail.next = prev
        next_to_tail.next = curr
        return head.next