class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        for tok in tokens:
            if tok == '+':
                stack.append(stack.pop()+stack.pop())
            elif tok == '*':
                stack.append(stack.pop()*stack.pop())
            elif tok == '-':
                stack.append(-stack.pop()+stack.pop())
            elif tok == '/':
                right = stack.pop()
                left = stack.pop()

                quotient = abs(left) // abs(right)
                if (left < 0) != (right < 0):
                    quotient = -quotient

                stack.append(quotient)
            else:
                stack.append(int(tok))
        return stack[-1] 
        