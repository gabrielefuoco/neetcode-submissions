class Solution:
    def isValid(self, s: str) -> bool:
        d={"(":")",
        "{":"}",
        "[":"]"}
        stack=[]
        for char in s:
            if char in d:
                stack.append(char)
            else:
                if stack and char==d[stack[-1]]:
                    stack.pop()
                else:
                    return False
        return not stack
                

        