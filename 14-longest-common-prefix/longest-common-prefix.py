class Solution:
    def longestCommonPrefix(self, strs: list[str]) -> str:
        

        op = strs[0]

        for i in range(len(op)):
            for word in strs:
                if i==len(word) or word[i]!=op[i]:
                    return op[:i]
        return op