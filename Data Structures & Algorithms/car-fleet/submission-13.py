class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        #position 
        #speed
        ps = list(zip(position, speed))
        ps.sort()
        stack = []
        res = 0

        for i in range(len(position) - 1, -1, -1):
            time = (target - ps[i][0])/ps[i][1]
            if stack and stack[-1] < time:
                res += 1
                stack.append(time)
            
            if not stack: 
                res += 1
                stack.append(time)
            # print(stack)
            
        return res