
class Solution:
    def longestPalindrome(self, s: str) -> str:
        self.res = s[0]

        def palindrome(i, j):
            count = 1
            while i >= 0 and j < len(s):
                count += 1
                if s[i] != s[j]:
                    break
                if j-i > len(self.res) - 1:
                    self.res = s[i:j+1]
                i -= 1 
                j += 1


        for i in range(len(s)):
            palindrome(i - 1, i + 1)
            palindrome(i, i + 1)
        return self.res