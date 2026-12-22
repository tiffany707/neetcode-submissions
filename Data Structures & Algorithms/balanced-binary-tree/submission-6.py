# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        self.flag = True

        def rec(n):
            if not n:
                return 0
            l = rec(n.left)
            r = rec(n.right)
            if abs(l - r) > 1:
                self.flag = False
                return 0
            
            return max(l, r) + 1

        rec(root)
        return self.flag 