class Solution:
    def checkValidString(self, s: str) -> bool:
        # count = 0
        # stack = [] 
        # for i in range(len(s)):
        #     if s[i] == '(' and count < len(s) // 2:
        #         stack.append(s[i])
        #         count += 1
        #     elif s[i] == "*":
        #         continue
        #     elif s[i] == ")":
        #         stack.pop()
        leftMin = 0
        leftMax = 0
        for c in s:
            if c == '(':
                leftMax += 1
                leftMin += 1
            elif c == ')':
                leftMax -= 1
                leftMin -= 1
            elif c == '*':
                leftMin -= 1
                leftMax += 1
            if leftMax < 0:
                return False
            if leftMin < 0:
                leftMin = 0
        return leftMin == 0
            
        
        
                
            
            

        