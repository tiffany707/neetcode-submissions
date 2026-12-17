#[0,2,0,3,1,0,1,3,2,1]
class Solution:
    def trap(self, height: List[int]) -> int:
        l = 0
        r = len(height) - 1
        maxL = height[0]
        maxR = height[r]
        res = 0

        while l < r:
            if maxL < maxR:
                l += 1
                maxL = max(maxL, height[l])
                if min(maxL, maxR) - height[l] > 0:
                    res += min(maxL, maxR) - height[l]
            else:
                r -= 1
                maxR = max(maxR, height[r])
                if min(maxL, maxR) - height[r] > 0:
                    res += min(maxL, maxR) - height[r]
        return res

                
