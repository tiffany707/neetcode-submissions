class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        lookup = set() #x,y
        res = 0 #3
        curr = 0 #2
        l = 0 #2
        #"yxzyz"
        for c in s:
            if c in lookup:
                while s[l] != c:
                    lookup.remove(s[l])
                    curr -= 1
                    l += 1
                l += 1
            else:
                lookup.add(c)
                curr += 1
                res = max(res, curr)
        return res