import heapq
class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        aL = collections.defaultdict(list)
        h = []

        for x, y, z in times:
            aL[x].append([z, y])
        
        heapq.heappush(h, [0, k])
        
        visited = set()

        time = 0
        while h:
            node = heapq.heappop(h)
            if node[1] in visited:
                continue

            visited.add(node[1])
            time = max(time, node[0])

            for neigh in aL[node[1]]:
                if neigh[1] not in visited:
                    heapq.heappush(h, [node[0] + neigh[0], neigh[1]])
          
        # print(len(visited))
        return time if len(visited) == n else -1



