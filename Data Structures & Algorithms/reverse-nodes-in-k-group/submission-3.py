# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next



class Solution:
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        dummy = p1 = ListNode()
        dummy.next = head
        p2 = dummy
        flag = False

        while p2:
            #get range
            for i in range(k):
                # print("p2: ", p2.val)
                if p2.next:
                    p2 = p2.next
                else:
                    flag = True
                    break
            if flag:
                # print("hi")
                break
            
            p3 = p1.next
            p4 =p1
            saveP2 = p2.next
            # print(p3.val, p2.next.val, p2.next.val)

            while p3 != saveP2:
                # print(p3.val, p2.next.val)
                temp = p3.next
                p3.next = p4
                p4 = p3
                p3 = temp
            
            # print("hi")
            temp = p1.next
            p1.next = p4
            p1 = temp
            p1.next = saveP2

            p2 = temp
        return dummy.next

            