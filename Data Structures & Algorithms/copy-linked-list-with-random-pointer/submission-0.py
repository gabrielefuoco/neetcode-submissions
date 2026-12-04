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
        mappa={None:None}
        curr=head
        while curr:
            mappa[curr] = Node(curr.val)
            curr=curr.next
        curr=head
        while curr:
            copia=mappa[curr]
            copia.next=mappa[curr.next]
            copia.random=mappa[curr.random]
            curr=curr.next
        return mappa[head]