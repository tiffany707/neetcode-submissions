class Solution:
    def numDecodings(self, s: str) -> int:
        p1 = 1
        p2 = 1

        for i in range(len(s) -  1, -1 , -1):

            if s[i] == "0":
                p2= p1
                p1 = 0
                continue

            if i + 1 < len(s):
                if s[i+1] == "0" and s[i] not in "12":
                    return 0
                if int(s[i:i+2]) <= 26:
                    temp = p1
                    p1 += p2
                    p2 = temp
                else:
                    p2 = p1
        return p1

            
