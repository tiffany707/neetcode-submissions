# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        
        # self.flag = False
        def rec(n):
            if not n:
                return False
            if n.val == subRoot.val:
                if check(n, subRoot):
                    return True
            
            return rec(n.left) or rec(n.right)

        def check(x, y):
            if not x and not y:
                return True
            if not x or not y or x.val != y.val:
                return False

            return check(x.left ,y.left) and check(x.right, y.right)

        
        return rec(root)