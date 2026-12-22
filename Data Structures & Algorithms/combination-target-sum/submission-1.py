class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        res = []
        subset = []

        def rec(i, total):
            if total == target:
                res.append(subset[:])
                return
            if total > target or i >= len(nums):
                return
            
            subset.append(nums[i])
            rec(i, total + nums[i])

            subset.pop()
            rec(i + 1, total)
        
        rec(0, 0)
        return res