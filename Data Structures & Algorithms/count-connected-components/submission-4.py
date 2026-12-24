class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        aL = [[] for i in range(n)]
        
        for x, y in edges:
            aL[x].append(y)
            aL[y].append(x)
        
        
        visit = set()
        for i in range(n):
            visit.add(i)

        total = 0
        visited = set()
        # print(visit)

        def rec(n, prev):
            visited.add(n)
            visit.remove(n)
            for neigh in aL[n]:
                if neigh != prev and neigh not in visited:
                    rec(neigh, n)
        

        while visit:
            # print(n)
            # print(visit)
            total += 1
            rec(next(iter(visit)), -1)
        return total



