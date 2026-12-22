class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        res = []
        subset = []
        nums.sort()

        def rec(i, total):
            if i >= len(nums):
                res.append(subset[:])
                return
            
            subset.append(nums[i])
            rec(i + 1, total + nums[i])
            
            subset.pop()
            while i + 1 < len(nums) and nums[i] == nums[i + 1]:
                i += 1
            rec(i + 1, total)
        rec(0,0)
        return res