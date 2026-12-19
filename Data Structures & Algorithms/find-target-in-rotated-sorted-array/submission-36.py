class Solution:
    def search(self, nums: List[int], target: int) -> int:
        l = 0
        r = len(nums) - 1

        while l <= r:
            m = (l + r ) // 2
            print(m, l, r)
           
            if nums[m] == target:
                return m
            elif nums[m] >= nums[0]:
                if target >= nums[0] and target < nums[m]:
                    r = m - 1
                else:
                    l = m + 1
            else:
                #[10,1,2,3,4,5,6]
                if target <= nums[-1] and target > nums[m]:
                    l = m + 1
                else:
                    r = m - 1
            print(m, l, r)
            

            
        return -1
