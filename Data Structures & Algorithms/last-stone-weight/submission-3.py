import heapq

class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        stones = [-x for x in stones]
        heapq.heapify(stones)

        while len(stones) > 1:
            s1 = abs(heapq.heappop(stones))
            s2 = abs(heapq.heappop(stones))

            if s1 < s2:
                stones.append(-(s2 - s1))
            elif s2 < s1:
                stones.append(-(s1 - s2))
        
        return -stones[0] if stones else 0