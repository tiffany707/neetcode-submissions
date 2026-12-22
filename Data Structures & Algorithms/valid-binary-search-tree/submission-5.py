# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        def rec(n, l ,u):
            if not n:
                return True

            if n.val <= l or n.val >= u:
                return False
            return rec(n.left, l, min(u, n.val)) and rec(n.right, max(n.val, l), u)
        return rec(root, float('-inf'), float('inf'))
            

