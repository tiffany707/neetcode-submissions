# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        self.res = 0

        def rec(n):
            if not n:
                return -1
            
            l = rec(n.left)
            r = rec(n.right)

            self.res = max(self.res, l + r + 2)

            return max(l, r) + 1
        
        rec(root)
        return self.res
