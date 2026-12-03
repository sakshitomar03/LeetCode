class Solution:
    def myAtoi(self, s: str) -> int:
        ans = 0
        sign = 1
        n = len(s)
        i = 0

        # 1. whitespace
        while i<n and s[i]==" ":
            i+=1
        
        # 2. signedness
        if i<n and s[i] in ('-', '+'):
            if s[i]=='-':
                sign = -1
            i+=1
        
        # 3. number
        while i<n and s[i].isnumeric():
            ans = ans * 10 + int(s[i])
            i+=1

        ans *= sign

        # 4. conversion
        INT_MIN, INT_MAX = -1*(2**31), (2**31)-1

        if ans < INT_MIN:
            return INT_MIN
        elif ans > INT_MAX:
            return INT_MAX
        else:
            return ans