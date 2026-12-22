# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

def mergeList(l1, l2):
    dummy = head = ListNode()

    while l1 and l2:
        if l1.val < l2.val:
            head.next = l1
            l1 = l1.next
        else:
            head.next = l2
            l2 = l2.next
        head = head.next
    
    if l1:
        head.next = l1
    else:
        head.next = l2
    
    return dummy.next


class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        if len(lists) <= 0:
            return None
            
        while len(lists) > 1:
            # print(lists)
            newList = []
            length = len(lists)
            for i in range(0, length, 2):
                l1 = lists[i]
                l2 = lists[i + 1] if i < len(lists) - 1 else None
                newList.append(mergeList(l1,l2))
            # print("hi", newList)
            lists = newList

        # print(lists)
        return lists[0]


    