class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        

        left=[]
        right=[]
        lm=1
        rm=1
        res=[]
        ln = len(nums)

        for i in nums:
            left.append(lm)
            lm*=i
        nums.reverse()
        for i in nums:
            right.append(rm)
            rm*=i

        right.reverse()

        for i in range(len(left)):
            res.append(left[i]*right[i])

        return res