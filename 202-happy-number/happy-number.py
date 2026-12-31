class Solution:
    def isHappy(self, n: int) -> bool:
        
        bag =set()
        summ=0
        while summ != 1:

            for ch in str(n):
                summ+=int(ch)**2
            if summ in bag:
                return False
            elif summ == 1:
                return True
            bag.add(summ)
            n = summ
            summ = 0