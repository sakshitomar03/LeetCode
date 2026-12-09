class Solution:
    def lengthOfLastWord(self, s: str) -> int:
        # s = s.strip()#remove whitespaces
        n = 0#length of the last word
        i = -1
        
        while s[i]==" ":
            i-=1

        while i >= -(len(s)) :
            if s[i]==" ":
                break
            n+=1
            i-=1

        return n