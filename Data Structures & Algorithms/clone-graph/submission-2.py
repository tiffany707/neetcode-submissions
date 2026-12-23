"""
# Definition for a Node.
class Node:
    def __init__(self, val: int = 0, neighbors: Optional[List['Node']] = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        if not node:
            return None
        root = Node(node.val, [])
        lookup = {node.val: [root, True]}

        def rec(node):
            lookup[node.val][1] = True
            for neigh in node.neighbors:
                if neigh.val not in lookup:
                    lookup[neigh.val] = [Node(neigh.val, []),False]
                lookup[node.val][0].neighbors.append(lookup[neigh.val][0])
                if not lookup[neigh.val][1]:
                    rec(neigh)
        rec(node)
        return root
