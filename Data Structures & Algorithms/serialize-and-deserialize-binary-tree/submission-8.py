# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

from collections import deque

class Codec:
    
    # Encodes a tree to a single string.
    def serialize(self, root: Optional[TreeNode]) -> str:
        q = deque()
        q.append(root)
        res = []

        while q:
            length = len(q)
            for i in range(length):
                node = q.popleft()
                if node:
                    res.append(str(node.val))
                    q.append(node.left)
                    q.append(node.right)
                else:
                    res.append("n")
        # print(res)
        return ",".join(res)
        
    # Decodes your encoded data to tree.
    def deserialize(self, data: str) -> Optional[TreeNode]:
        vals = data.split(",")
        if vals[0] == "n":
            return None
        root = TreeNode(int(vals[0]))
        q = deque()
        q.append(root)
        x = 1
        while q:
            length = len(q)
            for i in range(length):
                node = q.popleft()

                if vals[x] != "n":
                    node.left = TreeNode(int(vals[x]))
                    q.append(node.left)
                x += 1

                if vals[x] != "n":
                    node.right = TreeNode(int(vals[x]))
                    q.append(node.right)
                x += 1
        return root
            

