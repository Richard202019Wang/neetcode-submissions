# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        slow, fast = head, head
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
        
        dummy_h, new_slow = None, slow.next
        slow.next = None
        while new_slow:
            temp = new_slow.next
            new_slow.next = dummy_h
            dummy_h = new_slow
            new_slow = temp

        new_head = head
        while dummy_h:
            temp = new_head.next
            temp2 = dummy_h.next
            
            new_head.next = dummy_h
            dummy_h.next = temp
            
            new_head = temp
            dummy_h = temp2
        
