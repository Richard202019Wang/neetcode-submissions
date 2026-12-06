class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        for token in tokens:
            result = 0
            if token == "+":
                num1, num2 = int(stack.pop()), int(stack.pop())
                result += num1 + num2
                stack.append(result)
            elif token == "-":
                num1, num2 = int(stack.pop()), int(stack.pop())
                result += num2 - num1
                stack.append(result)
            elif token == "*":
                num1, num2 = int(stack.pop()), int(stack.pop())
                result += num1 * num2
                stack.append(result)
            elif token == "/":
                num1, num2 = int(stack.pop()), int(stack.pop())
                result += num2 / num1
                stack.append(result)
            else:
                stack.append(token)
        return int(stack[-1])

                