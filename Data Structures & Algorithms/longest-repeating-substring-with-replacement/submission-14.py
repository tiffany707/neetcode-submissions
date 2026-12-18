class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        # res = range of max freq + k
        lookup = [0] * 26
        maxF = 0 #1
        res = 0
        l = 0

        for i in range(len(s)):
            lookup[ord(s[i]) - ord('A')] += 1
            maxF = max(maxF, lookup[ord(s[i]) - ord('A')])
            while i - l - maxF + 1 > k:
                lookup[ord(s[l]) - ord('A')] -= 1
                l += 1
            res = max(res, i - l + 1)
        return res
