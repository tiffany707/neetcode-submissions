# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
       
        
        def rec(x, y):
            if not x and not y:
                return True
            if not x or not y or x.val != y.val:
                return False
            

            return rec(x.left, y.left) and rec(x.right, y.right)

        return rec(p, q)