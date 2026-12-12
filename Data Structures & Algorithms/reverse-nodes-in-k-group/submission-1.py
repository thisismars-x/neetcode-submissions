# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        if not head: return None
        tmp = []
        t = head
        while t:
            tmp.append(t.val)
            t = t.next

        for l in range(0, len(tmp), k):
            r = l + k - 1
            if r >= len(tmp): break
            while l <= r:
                tmp[l], tmp[r] = tmp[r], tmp[l]
                l += 1
                r -= 1

        t = head
        i = 0
        while t:
            t.val = tmp[i]
            t = t.next
            i += 1

        return head
        