class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if len(t) > len(s):
            return ""
        #"OUZODYXAZV"
        #"XYZ"
        res = [0,-1,float("Inf")]
        tLookup = collections.Counter(t)
        sLookup = collections.Counter(t)
        counter = len(tLookup)
        l = 0

        for i in range(len(s)):
            if s[i] in tLookup:
                l = i
                break
        
        for i in range(l, len(s)):
            if s[i] in sLookup:
                sLookup[s[i]] -= 1
                if sLookup[s[i]] == 0:
                    counter -= 1
                # elif sLookup[s[i]] < 0:
                #     while s[l] != s[i]:
                #         if s[l] in sLookup:
                #             sLookup[s[i]] += 1
                #             if sLookup[s[i]] == 1:
                #                 counter += 1
                #     l += 1
                #     while s[l] not in tLookup:
                #         l += 1
                #     sLookup[s[i]] += 1
            
            while counter == 0:
                # print(i, l)
                if i - l < res[2]:
                    res = [l, i, i-l]
                
                if s[l] in tLookup:
                    sLookup[s[l]] += 1
                    if sLookup[s[l]] > 0:
                        counter += 1
                l += 1
        
        ans = ""
        for i in range(res[0], res[1] + 1):
            ans += s[i]
        return ans
            