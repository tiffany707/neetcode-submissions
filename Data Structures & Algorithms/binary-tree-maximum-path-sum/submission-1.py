# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        self.res = -1001
        def rec(n):
            if not n:
                return 0
            
            l = rec(n.left)
            r = rec(n.right)

            self.res = max(self.res, l + n.val, r + n.val, n.val, l+r+n.val)

            return max(n.val, l+n.val, r+n.val)
            
        rec(root)
        return self.res
            
