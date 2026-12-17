import heapq
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        lookup = collections.Counter(nums)
        h = []

        for key, v in lookup.items():
            if len(h) < k:
                heapq.heappush(h, (v, key))
            else:
                if h[0][0] < v:
                    heapq.heappop(h)
                    heapq.heappush(h, (v, key))
        res = []
        for e in h:
            res.append(e[1])
        return res

        

            