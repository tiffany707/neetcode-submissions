class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        lookup ={
            "-": lambda a, b: a-b,
            "+": lambda a, b: a + b,
            "/": lambda a, b: int(a/b) ,
            "*": lambda a, b: a*b 
        }


        stack = []
        for i in range(len(tokens)):
            if tokens[i] in lookup:
                b = stack.pop()
                a = stack.pop()
                stack.append(lookup[tokens[i]](a,b))
            else:
                stack.append(int(tokens[i]))

        return stack[0]