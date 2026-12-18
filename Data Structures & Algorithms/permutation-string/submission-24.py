class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2):
            return False

        s1Lookup = [0] * 26
        lookup = [0] * 26

        for i in range(len(s1)):
            s1Lookup[ord(s1[i]) - ord('a')] += 1
            lookup[ord(s2[i]) - ord('a')] += 1
        
        counter = 0
        for i in range(len(lookup)):
            if lookup[i] == s1Lookup[i]:
                counter += 1
        if counter == 26:
            return True
        l = 0
        for i in range(len(s1), len(s2)):
            char = ord(s2[l]) - ord('a')
            lookup[ord(s2[l]) - ord('a')] -= 1
            if lookup[ord(s2[l]) - ord('a')] == s1Lookup[ord(s2[l]) - ord('a')]:
                counter += 1
            elif lookup[ord(s2[l]) - ord('a')] == s1Lookup[ord(s2[l]) - ord('a')] - 1:
                counter -= 1

            lookup[ord(s2[i]) - ord('a')] += 1
            if lookup[ord(s2[i]) - ord('a')] == s1Lookup[ord(s2[i]) - ord('a')]:
                counter += 1
            elif lookup[ord(s2[i]) - ord('a')] == s1Lookup[ord(s2[i]) - ord('a')] + 1:
                counter -= 1
            l += 1
            if counter == 26:
                return True
        return False
