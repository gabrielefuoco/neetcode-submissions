class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack=[]
        operator={'+', '-', '*',  '/'}
        for i in range (len(tokens)):
            if tokens[i] in operator:
                b=stack.pop()
                a=stack.pop()
                op = tokens[i]
                if op == '+':
                    ris = a + b
                elif op == '-':
                    ris = a - b
                elif op == '*':
                    ris = a * b
                elif op == '/':
                    ris = int(a / b)
                stack.append(ris)
            else:
                stack.append(int(tokens[i]))

        return stack[0]