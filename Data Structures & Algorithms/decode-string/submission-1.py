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
                digit = []
                while s[i].isnumeric():
                    digit.append(s[i])
                    i += 1
                stack.append(int("".join(digit)))
            if s[i] == "]":
                subStr = deque()
                while stack[-1] != '[':
                    subStr.appendleft(stack.pop())
                stack.pop() # remove '['

                stack.append(stack.pop() * "".join(subStr))
            else:
                stack.append(s[i])

            i += 1
        
        return "".join(stack)
        