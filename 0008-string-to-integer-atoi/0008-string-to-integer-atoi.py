class Solution:
    def myAtoi(self, s: str) -> int:
        n = len(s)
        ans = 0
        sign = 1
        index = 0

        #1. whitespace
        while index<n and s[index]==" ":
            index+=1

        #1. signedness
        if index<n and s[index] in ('-', '+'):
            if s[index]=='-':
                sign = -1
            index+=1

        #1. conversion
        while index<n and s[index].isnumeric():
            ans = ans*10+int(s[index])
            index+=1
        
        ans *= sign

        #1. rounding
        MIN_INT, MAX_INT = -1*(2**31), (2**31)-1

        if ans < MIN_INT:
            return MIN_INT 
        elif ans > MAX_INT:
            return MAX_INT
        else:
            return ans