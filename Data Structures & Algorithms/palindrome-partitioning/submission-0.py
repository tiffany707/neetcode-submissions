class Solution:
    def partition(self, s: str) -> List[List[str]]:
        res = []
        path = []

        def isPalindrome(l,r):
            while l < r:
                if s[l] != s[r]:
                    return False
                l += 1
                r -= 1
            return True

        def rec(i):
            if i >= len(s):
                res.append(path[:])
                return
            

            for x in range(i, len(s)):
                if isPalindrome(i, x):
                    path.append(s[i:x+1])
                    rec(x+1)
                    path.pop()

        rec(0)
        return res