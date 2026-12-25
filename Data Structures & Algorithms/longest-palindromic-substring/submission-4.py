
class Solution:
    def longestPalindrome(self, s: str) -> str:
        self.res = [0,0]

        def palindrome(i, j):
            count = 1
            while i >= 0 and j < len(s):
                count += 1
                if s[i] != s[j]:
                    break
                if j-i > self.res[1] - self.res[0]:
                    self.res = [i,j]
                i -= 1 
                j += 1


        for i in range(len(s)):
            palindrome(i - 1, i + 1)
            palindrome(i, i + 1)
        return s[self.res[0]:self.res[1] + 1]