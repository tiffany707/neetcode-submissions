class Solution:
    def rob(self, nums: List[int]) -> int:
        nums.append(0)

        p1 = nums[-1]
        p2 = nums[-2]
        for i in range(len(nums) - 3, 0, -1):
            temp = p2
            p2 = max(nums[i] + p1, p2)
            p1 = temp
        
        res1 = p2
    
        nums[-2] = 0
        p1 = nums[-1]
        p2 = nums[-2]
        for i in range(len(nums) - 3, -1, -1):
            temp = p2
            p2 = max(nums[i] + p1, p2)
            p1 = temp
        return max(p2, res1)