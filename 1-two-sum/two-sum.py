class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        
        mp = {}

        for i,n in enumerate(nums):
            curr = target - n  
            if curr in mp:
                return i,mp[curr]
            mp[n] = i 