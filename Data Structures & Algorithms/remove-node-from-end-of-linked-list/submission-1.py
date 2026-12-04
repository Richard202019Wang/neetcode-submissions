# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        
        dummy_h, fast = head, head
        cur_move = 0
        while fast:
            fast = fast.next
            cur_move += 1
            if cur_move > n and fast:
                dummy_h = dummy_h.next
        
        if cur_move == n:
            return head.next
        elif cur_move < n:
            return head
        else:
            dummy_h.next = dummy_h.next.next
            return head
        
        