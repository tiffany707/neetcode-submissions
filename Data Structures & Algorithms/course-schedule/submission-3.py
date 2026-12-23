
class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        lookup = collections.defaultdict(set)
        for x, y in prerequisites:
            lookup[x].add(y)
        visited = set()

        def rec(course):
            if course in visited:
                return False
            
            if lookup[course] == []:
                return True

            visited.add(course)
            for c in lookup[course]:
                if not rec(c):
                    return False

            lookup[course] = set()
            visited.remove(course) 
            return True
        
        for i in range(numCourses):
            if not rec(i):
                return False
        return True

