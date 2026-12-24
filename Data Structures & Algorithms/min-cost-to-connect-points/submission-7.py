import heapq
class Solution:
    def minCostConnectPoints(self, points: List[List[int]]) -> int:
        res = 0
        h = []
        visited = set()
        heapq.heappush(h, [0, points[0]])

        while h and len(visited) != len(points):
            node = heapq.heappop(h)
            if tuple(node[1]) in visited:
                continue
            # print(node)
            res += node[0]
            visited.add(tuple(node[1]))
            for x, y in points:
                if [x,y] != node[1]:
                    # print(x, y , node)
                    heapq.heappush(h, [abs(node[1][0]-x) + abs(node[1][1]-y) ,[x,y]])
        
        return res
