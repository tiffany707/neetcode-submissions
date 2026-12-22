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
                    if node.val >= 0:
                        res.append( "p" + str(node.val))
                    else:
                        res.append("m" + str(abs(node.val)))
                    q.append(node.left)
                    q.append(node.right)
                else:
                    res.append("n")
        # print(res)
        return "".join(res)
        
    # Decodes your encoded data to tree.
    def deserialize(self, data: str) -> Optional[TreeNode]:
        if data[0] == "n":
            return
        x = 1
        num = ""
        while data[x] not in "pmn":
            num += data[x]
            x += 1
        num = int(num)
        if data[0] == "m":
            num = -abs(num)
        root = TreeNode(int(num))
        q = deque()
        q.append(root)

        while q:
            length = len(q)
            for i in range(length):
                node = q.popleft()
                sign = data[x]
                num = ""
                if sign == "n":
                    x  += 1
                    num = "n"
                else:
                    x += 1
                    while x < len(data) and data[x] not in "pmn":
                        num += data[x]
                        x += 1
                    num = int(num)
                    if sign == "m":
                        num = -abs(num)    
                
                if num != "n":
                    node.left = TreeNode(int(num))
                    q.append(node.left)
                
                sign = data[x]
                num = ""
                if sign == "n":
                    x += 1
                    num = "n"
                else:
                    x += 1
                    while x < len(data) and data[x] not in "pmn":
                        num += data[x]
                        x += 1
                    num = int(num)
                    if sign == "m":
                        num = -abs(num)    

                if num != "n":
                    node.right = TreeNode(num)
                    q.append(node.right)
        return root
            

