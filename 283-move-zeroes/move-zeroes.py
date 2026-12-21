class Solution:
    def moveZeroes(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        w = 0 
        r = 0

        while r<=len(nums)-1:
            if nums[r]!=0:
                nums[w],nums[r]=nums[r],nums[w]
                w+=1
            r+=1
        return nums