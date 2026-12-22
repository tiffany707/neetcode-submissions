# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        self.p = 0
        lookup = {e:i for i, e in enumerate(inorder)}
        # print(lookup)
        def rec(l, u):
            if l >= u:
                return None
            # print(self.p, l, u)

            i = lookup[preorder[self.p]]
            # print("i", arr[i+1:], i)
            newNode = TreeNode(preorder[self.p])
            self.p += 1
            newNode.left = rec(l, i)
            newNode.right = rec(i + 1, u)
            return newNode

        return rec(0, len(inorder))