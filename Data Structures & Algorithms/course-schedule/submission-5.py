
class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        aL = [[] for i in range(numCourses)]
        inD = [0] * numCourses

        for p, c in prerequisites:
            inD[c] += 1
            aL[p].append(c)

        q = collections.deque()
        for i in range(numCourses):
            if inD[i] == 0:
                q.append(i)
        taken = 0

        while q:
            length = len(q)
            for i in range(length):
                taken += 1
                node = q.popleft()
                for neigh in aL[node]:
                    inD[neigh] -= 1
                    if inD[neigh] == 0:
                        q.append(neigh)
        
        return taken == numCourses
