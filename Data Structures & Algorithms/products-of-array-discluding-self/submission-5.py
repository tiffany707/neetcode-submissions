class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        #[1,2,4,6]
        #[1,2,8,24] l 
        #[48,48,24,6] r 

        l = [0] * len(nums)
        l[0] = nums[0]
        r = [0]  * len(nums)
        r[-1] = nums[-1]
        res = [0] * len(nums)

        for i in range(1, len(nums)):
            #l 
            l[i] = l[i - 1] * nums[i]
            #r
            r[-i - 1] = r[-i] * nums[-i - 1]
        
        res[0] = r[1]
        res[-1] = l [-2]

        for i in range(1, len(nums) - 1):
            res[i] = l[i-1] * r[i + 1]
        # print(l)
        # print(r)
        return res

      