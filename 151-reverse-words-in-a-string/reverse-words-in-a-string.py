class Solution:
    def reverseWords(self, s: str) -> str:
        
        r = len(s)-1
        l = r
        res =[]

        while l>=0:
            if s[l]==" ":
                if l < r:
                    res.append(s[l+1:r+1])
                r=l-1
            l-=1
        l=0
        
        if r>=0:
            res.append(s[0:r+1])
        return " ".join(res)
            