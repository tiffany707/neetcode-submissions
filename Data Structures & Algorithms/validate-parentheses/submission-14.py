class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        lookup = {"[":"]", "{":"}", "(":")"}

        for p in s:
            if p in lookup:
                stack.append(p)
            else:
                if stack:
                    top = stack.pop()
                    if lookup[top] != p:
                        return False
                else:
                    return False
        return True if not stack else False