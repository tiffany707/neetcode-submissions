import heapq

class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        res = []
        x1 = 0 
        y1 = 0
        for i, p in enumerate(points):
            x2 = p[0]
            y2 = p[1]
            res.append([ (math.sqrt((x1 - x2)**2 + (y1 - y2)**2)), i])
        
        heapq.heapify(res)
        ans = []
        for i in range(k):
            coord = heapq.heappop(res)
            ans.append(points[coord[1]])
        return ans