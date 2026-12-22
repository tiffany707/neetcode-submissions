import heapq
from collections import deque
class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        lookup = [0] * 26
        q = deque()
        h = []
        time = 0
        for i in range(len(tasks)):
            lookup[ord(tasks[i]) - ord('A')] += 1
        
        for i, e in enumerate(lookup):
            if e > 0:
                heapq.heappush(h, [-e, i])
        
        while q or h:
            # print(q, time)
            while q and q[0][1] == time:
                val = q.popleft()
                heapq.heappush(h, [-lookup[val[0]], val[0]])
            
            if h:
                val = heapq.heappop(h)
                lookup[val[1]] -= 1
                if lookup[val[1]] > 0:
                    q.append([val[1], time + n + 1])

            time += 1
        return time
        

