class Solution:
    def isValid(self, s: str) -> bool:
        if len(s) == 1: return False
        if len(s) == 0: return True
        parenStack = []
        
        for i in range(len(s)):
            if s[i] == '(' or s[i] == '[' or s[i] == '{':
                parenStack.append(s[i])
            elif not parenStack: 
                return False
            elif parenStack[-1] == '(' and s[i] != ')' or parenStack[-1] == '{' and s[i] != '}' or parenStack[-1] == '[' and s[i] != ']':
                return False 
            else:
                parenStack.pop()

        return  len(parenStack) ==0

        """
            s="[(])"
            for i in range len(s):
                start at 0
                we see an opener
                [, append it
                and iterate i to 1
                i at , (
                append
                iterate 
                i at ]...
                not opener, so.. check elif 
                s[-1] --> should be (
                and s[i] is ]... 
        """