# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        self.res = -1
        self.total = 0
        def rec(n):
            if not n:
                return 
            
            rec(n.left)
            self.total += 1
            if self.total == k:
                self.res = n.val
                return
            r = rec(n.right)
            return 

        rec(root)
        return self.res