class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        lookup = collections.Counter(s1)
        count = len(lookup)
        l = 0

        for i in range(len(s2)):
            if lookup[s2[i]] == 0:
                while l < i and s2[l] != s2[i]:
                    if lookup[s2[l]] == 0:
                        count += 1
                    lookup[s2[l]] += 1
                    l += 1
                l += 1
            else:
                lookup[s2[i]] -= 1
                if lookup[s2[i]] == 0:
                    count -= 1
                if count == 0:
                    return True
        return False