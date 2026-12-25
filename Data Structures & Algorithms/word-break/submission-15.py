class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        lookup = [False] * (len(s) + 1)

        lookup[-1] = True

        for i in range(len(s) - 1, -1 ,-1):
            for w in wordDict:
                if len(w) + i < len(lookup) and s[i: i +len(w)] == w:
                    lookup[i] = lookup[i + len(w)]
                    if lookup[i]:
                        break
        return lookup[0]