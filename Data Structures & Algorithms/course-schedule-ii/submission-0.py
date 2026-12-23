class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        aL = [[] for i in range(numCourses)]
        inD = [0] * numCourses

        for c, p in prerequisites:
            aL[p].append(c)
            inD[c] += 1
        
        q = collections.deque()

        for i in range(numCourses):
            if inD[i] == 0:
                q.append(i)
        
        res = []
        while q:
            length = len(q)
            
            for i in range(length):
                node = q.popleft()
                res.append(node)
                for neigh in aL[node]:
                    inD[neigh] -= 1
                    if inD[neigh] == 0:
                        q.append(neigh)
        
        return res if len(res) == numCourses else []