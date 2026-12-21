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
        if not head:
            return head

        lookup = {}

        p1 = head
        while p1:
            node = Node(0)
            lookup[p1] = node
            p1 = p1.next
        
        p1 = lookup[head]
        dummy = Node(0, p1)
       

        while head:
            if head.next:
                p1.next = lookup[head.next]
            if head.random:
                p1.random = lookup[head.random]
            p1.val = head.val
            head = head.next
            p1 = p1.next
        
        return dummy.next
