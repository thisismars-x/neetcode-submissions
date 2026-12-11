"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        from collections import defaultdict
        d = defaultdict(lambda: Node(0))
        d[None] = None

        tmp = head

        while tmp:
            d[tmp].val = tmp.val
            d[tmp].next = d[tmp.next]
            d[tmp].random = d[tmp.random]
            tmp = tmp.next

        return d[head]
        