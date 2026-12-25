class Solution:
    def isValid(self, s: str) -> bool:
        stack = []

        for i in s:
            if i == '(' or i == '[' or i == '{':
                stack.append(i)

            elif (len(stack) != 0) and ((i == ')' and stack[-1] == '(') or (i == ']' and stack[-1] == '[') or (i == '}' and stack[-1] == '{')):

                    stack.pop()
            else:
                return False
        return len(stack) == 0



# uisng Map    

class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        map = {
                "(" : ")",
                "[" : "]",
                "{" : "}"
        }

        for i in s:
            if map.get(i):
                stack.append(i)

            elif (len(stack) != 0) and (i == map[stack[-1]]):
                    stack.pop()
            else:
                return False

        return len(stack) == 0