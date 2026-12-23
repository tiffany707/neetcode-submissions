class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        lookup = {"2":"abc", "3": "def", "4": "ghi", "5":"jkl", "6": "mno", "7":"pqrs", "8":"tuv", "9":"wxyz"}

        res = []
        path = []

        if not digits:
            return []

        def rec(i):
            if i >= len(digits):
                res.append("".join(path))
                return

            
            for x in range(len(lookup[digits[i]])):
                num = digits[i]
                path.append(lookup[num][x])
                rec(i + 1)
                path.pop()
            
        rec(0)
        return res
