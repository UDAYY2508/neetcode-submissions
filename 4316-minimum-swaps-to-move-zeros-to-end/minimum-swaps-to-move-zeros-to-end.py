class Solution:
    def minimumSwaps(self, nums: list[int]) -> int:
        
        left = 0
        right = len(nums)-1
        swap = 0
        while left<right:
            if nums[right]==0:
                right-=1
            elif nums[left]==0 and nums[right]!=0:
                nums[left],nums[right]=nums[right],nums[left]
                right-=1
                left+=1
                swap+=1
            else:
                left+=1
        return swap