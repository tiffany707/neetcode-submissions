class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        candidates.sort()
        res = []
        subset = []
        # print(candidates)
        def rec(i, total):
            # print(subset, i, total)
            if target == total:
                res.append(subset[:])
                return
            if total > target or i >= len(candidates):
                return
            

            subset.append(candidates[i])
            rec(i+1, total + candidates[i])

            subset.pop()
            while i + 1 < len(candidates) and candidates[i] == candidates[i+1]:
                i += 1
            
            rec(i + 1, total)
        
        rec(0, 0)
        return res