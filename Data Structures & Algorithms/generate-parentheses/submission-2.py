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
            if o > c:
                return
            
            if o - 1 >= 0:
                path.append("(")
                rec(o - 1, c)
                path.pop()
            
            if c - 1 >= 0:
                path.append(")")
                rec(o, c - 1)
                path.pop()
        
        rec(op, cl)
        return res