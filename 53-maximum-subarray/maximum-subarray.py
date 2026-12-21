class Solution:
    def maxSubArray(self, nums: list[int]) -> int:
        
        

        maxx = float("-inf") 
        curr = 0
        for i in nums:
            curr+=i
            maxx = max(curr,maxx)
            if curr<0:
                curr=0
        return maxx