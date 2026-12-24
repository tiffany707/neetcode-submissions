class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        lookup = [x for x in range(len(edges) + 1)]

        def find(x):
            if lookup[x] == x:
                return x
            return find(lookup[x])
        
        def union(x, y):
            rootX = find(x)
            rootY = find(y)

            if rootX == rootY:
                return False
            
            lookup[rootY] = rootX
            return True
        
        for x, y in edges:
            if not union(x,y):
                return [x,y]



        
        

