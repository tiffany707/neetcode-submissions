
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        lookup = collections.defaultdict(list)
        arr = [0] * 26

        for s in strs:
            for c in s:
                arr[ord(c) - ord('a')] += 1
            lookup[tuple(arr)].append(s)
            arr = [0] * 26
        
        res = []
        for v in lookup.values():
            res.append(v)
        return res