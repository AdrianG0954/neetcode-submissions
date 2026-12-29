class Solution:
    def decodeString(self, s: str) -> str:
        """
        k can be max 300 
        valid inputs

        will always contain int before '['
        
        stack problem
        """
        stack = []
        n = len(s)
        i = 0
        while i < n:
            if s[i].isnumeric():
                digit = ""
                while s[i].isnumeric():
                    digit += s[i]
                    i += 1
                stack.append(int(digit))
            if s[i] == "]":
                subStr = ""
                while stack[-1] != '[':
                    subStr = stack.pop() + subStr
                stack.pop()

                stack.append(stack.pop() * subStr)
            else:
                stack.append(s[i])

            i += 1
        
        return "".join(stack)
        