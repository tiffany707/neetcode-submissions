class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        cl = n 
        op = n
        res = []
        path = []

        def rec(o, c):
            print(o,c, path)
            if c == 0 and o == 0:
                res.append("".join(path))
                return
            if c == -1 or o == -1 or o > c:
                return
            
            
            path.append("(")
            rec(o - 1, c)

            path.pop()
            path.append(")")
            rec(o, c - 1)
            path.pop()
        
        rec(op, cl)
        return res