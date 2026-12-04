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
        node_hash = {None : None}
        d_head = head
        while d_head:
            copy = Node(d_head.val)
            node_hash[d_head] = copy
            d_head = d_head.next
        d_head = head
        while d_head:
            c = node_hash[d_head]
            c.next = node_hash[d_head.next]
            c.random = node_hash[d_head.random]
            d_head = d_head.next
        return node_hash[head]
        
        
        