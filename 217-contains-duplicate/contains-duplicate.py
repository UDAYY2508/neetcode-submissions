class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        
        dup = set(nums)
        if len(nums) == len(dup):
            return False 
        return True 