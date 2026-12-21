# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        
        p1 = l1
        p2 = l2
        dummy = ListNode()
        head = dummy
        carry = 0

        while p1 and p2:
            if p1.val + p2.val + carry < 10:
                dummy.next = ListNode(p1.val + p2.val + carry)
                carry = 0
            else:
                dummy.next = ListNode(p1.val + p2.val + carry - 10)
                carry = 1
            p1 = p1.next
            p2 = p2.next
            dummy = dummy.next
        
        while p1:
            if p1.val + carry < 10:
                dummy.next = ListNode(p1.val + carry)
                carry = 0
            else:
                dummy.next = ListNode(p1.val + carry - 10)
                carry = 1
            p1 = p1.next
            dummy = dummy.next


        while p2:
            if p2.val + carry < 10:
                dummy.next = ListNode(p2.val + carry)
                carry = 0
            else:
                dummy.next = ListNode(p2.val + carry - 10)
                carry = 1
            p2 = p2.next
            dummy = dummy.next

        
        if carry == 1:
            dummy.next = ListNode(1)

        return head.next
    
            
        
        