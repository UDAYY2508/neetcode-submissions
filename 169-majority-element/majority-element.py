class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        maxx = 0
        cou = {}
        n = len(nums)
        for i in nums:
            cou[i]=cou.get(i,0)+1

        for val in nums:
            if cou[val] > n//2:
                res = val 

        return  res