# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        
        def rec(n):
            if not n:
                return
            rec(n.left)
            rec(n.right)
            temp = n.right 
            n.right = n.left
            n.left = temp
        
        rec(root)
        return root