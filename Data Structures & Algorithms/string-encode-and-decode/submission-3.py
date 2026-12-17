class Solution:

    def encode(self, strs: List[str]) -> str:
        res = ""
        for s in strs:
            res += f"{len(s)}#{s}"
        return res

    def decode(self, s: str) -> List[str]:
        res = []
        i = 0
        while i < len(s):
            n = ""
            word = ""
            while s[i] !=  "#":
                n += s[i]
                i += 1
            print(n)
            n = int(n)
            i += 1
            for j in range(n):
                word += s[i]
                i += 1
            res.append(word)
        return res