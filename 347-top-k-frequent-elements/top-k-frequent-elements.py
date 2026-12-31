class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        import heapq
        bag={}
        heap=[]
        for i in nums:
            bag[i]=bag.get(i,0)+1

        for num,frq in bag.items():
            heapq.heappush(heap,(frq,num))
            if len(heap)>k:
                heapq.heappop(heap)
        return [num for frq,num in heap]