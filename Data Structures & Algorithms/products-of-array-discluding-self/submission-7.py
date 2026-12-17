class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        #[1,2,4,6]
        #[1,2,8,48] l 
        #[48,48,24,6] r 

        res = [0] * len(nums)
        res[0] = nums[0]

        for i in range(1, len(nums)):
            res[i] = nums[i] * res[i-1]
        # print(res)
        # f = res[-1]
        res[-1] = res[-2]
        r = nums[-1]
        
        for i in range(len(nums) - 2, 0, -1):
            
            res[i] = res[i - 1] * r
            r *= nums[i]
        res[0] = r

        return res
      