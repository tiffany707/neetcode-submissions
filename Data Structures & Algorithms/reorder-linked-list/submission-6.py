# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        p1 = head
        p2 = head
        # dummy = ListNode()

        while p2 and p2.next:
            p1 = p1.next
            p2 = p2.next.next

        p2 = p1.next
        p1.next = None
        p1 = None

        while p2:
            temp = p2.next
            p2.next = p1
            p1 = p2
            p2 = temp

        #p1 = the end of the list now 

        p2 = p1
        p1 = head
        

        while p1 and p2:
            temp = p1.next
            p1.next = p2
            p1 = temp

            temp = p2.next
            p2.next = p1
            p2 = temp
