class Solution:
    def findMin(self, nums: List[int]) -> int:
        l = 0
        r = len(nums) - 1

        while l < r:
            m = (l + r ) // 2
            # print(m, l, r)
           
            if nums[m] > nums[0]:
                if nums[m] < nums[len(nums) - 1]:
                    r = m
                    #[2  5, 1]
                else:
                    l = m + 1
                    
            else:
                if nums[m] < nums[len(nums) - 1]:
                    #[9  10  5,1 2]
                    r = m 
                    
                else:
                    l = m + 1
            # print(m, l, r)
            
        return nums[l]
