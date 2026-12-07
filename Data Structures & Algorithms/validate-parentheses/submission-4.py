class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        for char in s:
            if char in ["(", "{", "["]:
                stack.append(char)
            else:
                if not stack:
                    return False
                else:
                    cur = stack.pop()
                    if char == ")" and cur == "(":
                        continue
                    elif char == "]" and cur == "[":
                        continue
                    elif char == "}" and cur == "{":
                        continue
                    return False
        return False if stack else True