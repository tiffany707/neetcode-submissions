# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        
        def rec(n, m):
            if not n:
                return 0
            
            if m <= n.val:
                return rec(n.left, max(m, n.val)) + rec(n.right, max(m, n.val)) + 1
            return rec(n.left, max(m, n.val)) + rec(n.right, max(m, n.val))
        
        return rec(root, root.val)


