class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        lookup = [0] * len(heights)
        stack = []
        stack.append([heights[0],0])

        for i in range(1, len(heights)):
            while stack and stack[-1][0] > heights[i]:
                val = stack.pop()
                lookup[val[1]] += i - val[1] 
                if stack:
                     lookup[val[1]] += val[1] - stack[-1][1] - 1
                if not stack:
                    lookup[val[1]] += val[1]  
                lookup[val[1]] *= val[0]
            stack.append([heights[i],i])

        while stack:
            val = stack.pop()
            lookup[val[1]] += len(heights) - val[1]
            if stack:
                lookup[val[1]] += val[1] - stack[-1][1] -1
            if not stack:
                lookup[val[1]] += val[1]  
            lookup[val[1]] *= val[0]

        # print(lookup)
        return max(lookup)
                