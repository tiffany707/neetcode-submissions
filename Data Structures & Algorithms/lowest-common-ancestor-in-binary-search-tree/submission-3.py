# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        self.res = float("inf")
        def rec(n):
            if not n:
                return [False, False]
            

            l = rec(n.left)
            r = rec(n.right)

            if l[0] or r[0]:
                l[0] = True
            if l[1] or r[1]:
                l[1] = True

            if n == p:
                l[0] = True
            if n == q:
                l[1] = True
            
            
            if l[0] and l[1] and self.res == float('inf'):
                self.res = n
            return l

        rec(root)
        return self.res


