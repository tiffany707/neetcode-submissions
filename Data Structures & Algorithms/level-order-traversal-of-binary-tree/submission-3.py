# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        # if not root:
        #     return []
        q = collections.deque()
        q.append(root)
        res = []

        while q:
            # tempQ = collections.deque()
            tempRes = []
            length = len(q)
            for i in range(length):
                node = q.popleft()
                if node:
                    tempRes.append(node.val)
                    q.append(node.left)
                    q.append(node.right)
            # q = tempQ
            if tempRes:
                res.append(tempRes)
        return res
                