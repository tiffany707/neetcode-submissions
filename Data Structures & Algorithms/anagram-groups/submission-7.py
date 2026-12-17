class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        lookup = collections.defaultdict(list)

        for s in strs:
            sSort = tuple(sorted(s))
            lookup[sSort].append(s)

        # print(lookup)
        res = []
        for v in lookup.values():
            res.append(v)
        return res