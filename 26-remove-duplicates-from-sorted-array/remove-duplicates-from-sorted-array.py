class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        
        w = 0
        r = w+1

        while r<=len(nums)-1:
            if nums[r]!=nums[w]:
                nums[w+1] = nums[r]
                w+=1
            r+=1
        return w+1
    