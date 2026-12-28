class Solution:
    def reverseWords(self, s: str) -> str:
        
        rev = s.split()
        rev = rev[::-1]
        return " ".join(rev)
