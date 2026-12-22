# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        if not root:
            return []
        q = collections.deque()
        q.append(root)
        res = []

        while q:
            tempQ = collections.deque()
            tempRes = []
            while q:
                node = q.popleft()
                tempRes.append(node.val)
                if node.left:
                    tempQ.append(node.left)
                if node.right:
                    tempQ.append(node.right)
            q = tempQ
            res.append(tempRes)
        return res
                