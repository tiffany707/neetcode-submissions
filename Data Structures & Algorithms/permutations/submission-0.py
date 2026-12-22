class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        
        def rec(nums):
            if not nums:
                return [[]]
            
            perms = rec(nums[1:])
            res = []

            for p in perms:
                for i in range(len(p) + 1):
                    rCopy = p[:]
                    rCopy.insert(i, nums[0])
                    res.append(rCopy)
            return res
        
        return rec(nums)
