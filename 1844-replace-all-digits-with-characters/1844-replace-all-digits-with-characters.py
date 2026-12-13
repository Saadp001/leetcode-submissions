class Solution:
    def replaceDigits(self, s: str) -> str:
        new = ''
        n = len(s)
        i = 1
        while i < n:
            new+=s[i-1] 
            new+= chr(ord(s[i-1])+int(s[i]))
            i+=2
           
            

        return new+s[n-1] if n % 2 != 0 else new     