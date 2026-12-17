class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        #[1,2,4,6] r 
        #[1,1,2,8] l 


        res = [0] * len(nums)
        res[0] = 1

        for i in range(1, len(nums)):
            res[i] = nums[i - 1] * res[i-1]
   
        suffix = 1
        
        for i in range(len(nums) - 1, -1, -1):
            res[i] *= suffix
            suffix *= nums[i]
        # res[0] = r

        return res
      