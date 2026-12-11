class Solution:
    def reverseVowels(self, s: str) -> str:
        left = 0
        right = len(s) -1
        lis = list(s)
        vo = ['a','e','i','o','u','A','E','I','O','U']
        while left < right:
            if lis[left] not in vo:
                left+=1
            elif lis[right] not in vo:
                right-=1

            elif lis[left] in vo and lis[right] in vo:
                lis[left], lis[right] = lis[right], lis[left]
                left+=1
                right-=1

        return "".join(lis)        

        