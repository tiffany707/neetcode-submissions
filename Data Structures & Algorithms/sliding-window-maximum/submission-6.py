from collections import deque
class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        q = deque()
        l = 0
        res = []

        for i in range(k):
            while q and nums[i] > nums[q[-1]]:
                q.pop()
            q.append(i)
        res.append(nums[q[0]])

        for i in range(k, len(nums)):
            l += 1
            while q and nums[i] > nums[q[-1]]:
                q.pop()    
            q.append(i)
            while q and q[0] < l:
                q.popleft()    
            res.append(nums[q[0]])

        return res

