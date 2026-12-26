class Solution:
    def isValid(self, s: str) -> bool:

        stack = []
        for c in s:
            match c:
                case '(' | '{' | '[':
                    stack.append(c)
                case ')':
                    if stack == [] or stack[-1] != '(':
                        return False
                    stack.pop()
                case '}':
                    if stack == [] or stack[-1] != '{':
                        return False
                    stack.pop()
                case ']':
                    if stack == [] or stack[-1] != '[':
                        return False
                    stack.pop()
        return stack == []