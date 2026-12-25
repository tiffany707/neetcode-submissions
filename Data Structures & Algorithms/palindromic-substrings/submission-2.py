class Solution:
    def countSubstrings(self, s: str) -> int:
        self.res = len(s)

        def palindrome(i, j):
            while i >= 0 and j < len(s) and s[i] == s[j]:
                self.res += 1
                i -= 1
                j += 1


        for i in range(len(s)):
            palindrome(i, i + 1)
            palindrome(i - 1, i + 1)
        
        return self.res