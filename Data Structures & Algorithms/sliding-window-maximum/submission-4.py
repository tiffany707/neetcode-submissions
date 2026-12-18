import heapq
class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        h = []
        l = 0
        lookup = collections.defaultdict(int)
        res = []
        for i in range(k):
            lookup[nums[i]] += 1
            heapq.heappush(h, -nums[i])
        res.append(-h[0])

        
        for i in range(k, len(nums)):
            lookup[nums[l]] -= 1
            lookup[nums[i]] += 1
            heapq.heappush(h, -nums[i])
            l += 1
            while lookup[-h[0]] == 0:
                # print(h)
                heapq.heappop(h)
            res.append(-h[0])
        return res