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
        if not head: return None
        table = {None: None}

        tmp = head
        while tmp:
            if not tmp in table: table[tmp] = Node(-1)
            if not tmp.next in table: table[tmp.next] = Node(-1)
            if not tmp.random in table: table[tmp.random] = Node(-1)
            table[tmp].val = tmp.val
            table[tmp].next = table[tmp.next]
            table[tmp].random = table[tmp.random]
            tmp = tmp.next

        return table[head]