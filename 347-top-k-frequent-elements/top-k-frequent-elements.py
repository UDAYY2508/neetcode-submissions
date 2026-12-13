class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        import heapq
        mp={}
        heap=[]

        for i in nums:
            mp[i] = mp.get(i,0)+1

        for c,n in mp.items():

            heapq.heappush(heap,(n,c))
            if len(heap)>k:
                heapq.heappop(heap)
        return [n for c,n in heap]



