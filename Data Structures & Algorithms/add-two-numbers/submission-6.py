# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        new_head = ListNode(0, None)
        dummy = new_head
        has_1 = 0
        while l1 or l2 or has_1:
            v1, v2 = l1.val if l1 else 0, l2.val if l2 else 0
            cur = v1 + v2 + has_1
            l = cur % 10
            has_1 = cur // 10

            cur_node = ListNode(l, None)
            new_head.next = cur_node
            new_head = new_head.next
            l1, l2 = l1.next if l1 else None, l2.next if l2 else None
        return dummy.next
        # while l1 or l2:
        #     v1, v2 = l1.val if l1 else 0, l2.val if l2 else 0
        #     cur = v1 + v2
        #     l = cur % 10
        #     cur_node = None
        #     if has_1:
        #         l += 1
        #     if l == 10:
        #         cur_node = ListNode(0, None)
        #         new_head.next = cur_node
        #         new_head = new_head.next
        #         l1, l2 = l1.next if l1 else None, l2.next if l2 else None
        #         has_1 = 1
        #         continue
        #     else:
        #         cur_node = ListNode(l, None)
        #         new_head.next = cur_node
        #         new_head = new_head.next
        #         l1, l2 = l1.next if l1 else None, l2.next if l2 else None
        #         has_1 = cur // 10
        
        # if has_1:
        #     cur_node = ListNode(1, None)
        #     new_head.next = cur_node
        # return dummy.next

        