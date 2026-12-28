import operator
class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        result = 0
        stack = []
        set = {'+', '-', '*', '/'}

        for i in range(len(tokens)):
            if tokens[i] == '+':
                b = stack.pop()
                a = stack.pop()
                stack.append(a + b)
            elif tokens[i] == '-':
                b = stack.pop()
                a = stack.pop()
                stack.append(a - b)
            elif tokens[i] == '*':
                b = stack.pop()
                a = stack.pop()
                stack.append(a * b)
            elif tokens[i] == '/':
                b = stack.pop()
                a = stack.pop()
                stack.append(int(a / b))
            else:
                stack.append(int(tokens[i]))

        if stack:
            return stack[-1]
        else:
            return 0


        