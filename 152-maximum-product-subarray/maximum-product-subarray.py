class Solution:
    def maxProduct(self, nums: list[int]) -> int:
        minSUM=1
        maxSUM=1
        res=max(nums)

        for i in nums:
            if i == 0:
                minSUM=1
                maxSUM = 1
                continue 
            temp = maxSUM*i
            maxSUM = max(i,maxSUM*i,minSUM*i)
            minSUM = min(temp,minSUM*i,i)
            res = max(maxSUM,res)
        return res