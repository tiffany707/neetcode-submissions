class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        cost.append(0)
        one = cost[-1]
        two = cost[-2]
        for i in range(len(cost) - 1, -1 ,-1):
            temp = two
            two = cost[i] + min(one, two)
            one = temp
        
        return min(one, two)