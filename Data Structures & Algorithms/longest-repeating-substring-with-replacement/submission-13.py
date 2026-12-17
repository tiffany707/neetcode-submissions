class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        #"XYYXZ" k:1
        res = 0
        maxF = 0
        l = 0
        lookup = [0] * 26

        for i in range(len(s)):
            lookup[ord(s[i]) - ord('A')] += 1
            maxF = max(lookup[ord(s[i]) - ord('A')], maxF)
            while i - l - maxF + 1 > k:
                print(i, l)
                lookup[ord(s[l]) - ord('A')] -=1
                l += 1
            # print(i, i - l + 1)
            res = max(res, i - l + 1)
        
        return res 
