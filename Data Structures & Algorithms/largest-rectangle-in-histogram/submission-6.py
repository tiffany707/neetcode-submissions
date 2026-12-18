class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        stack = []
        maxArea = 0

        for i in range(len(heights)):
            minI = i
            while stack and stack[-1][0] >= heights[i] :
                val = stack.pop()
                area = (i - val[1]) * val[0]
                maxArea = max(area, maxArea)
                minI = val[1]
            stack.append([heights[i], minI])
       
        while stack:
            val = stack.pop()
            area = (len(heights) - val[1]) * val[0]
            maxArea = max(area, maxArea)

        return maxArea
            
