class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        aL = [[] for x in range(n)]

        for x, y in edges:
            aL[x].append(y)
            aL[y].append(x)
        
        visited = set()

        def rec(n, prev):

            visited.add(n)
            
            for neigh in aL[n]:
                if neigh in visited and neigh != prev:
                    return False
                if prev != neigh:
                    if not rec(neigh, n):
                        return False
            
            return True

        
        return True if rec(0, -1) and len(visited) == n  else False