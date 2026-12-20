class Solution:
    def isValid(self, s: str) -> bool:
        
        chk ={")":"(",
            "]":"[",
            "}":"{"}
    
        stack = []

        for i in s:
            if i in chk:
                if stack and stack[-1]==chk[i]:
                    stack.pop()
                else:
                    return False
            else:
                stack.append(i)
        
        return stack==[]
        

                
