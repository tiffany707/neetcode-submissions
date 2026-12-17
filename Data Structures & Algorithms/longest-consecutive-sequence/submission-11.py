class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        lookup = set(nums)
        res = 0

        for n in lookup:
            if n - 1 not in lookup:
                count = 1
                while n + 1 in lookup:
                    n += 1
                    count += 1
                res = max(res, count)
        return res
