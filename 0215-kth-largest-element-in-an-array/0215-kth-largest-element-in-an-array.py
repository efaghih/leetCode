import heapq
class Solution:
    def findKthLargest(self, nums: list[int], k: int) -> int:
            
        
        maxH = [-x for x in nums]
        heapq.heapify(maxH)
        
        i = 0
        while i <= k-2:
            heapq.heappop(maxH)
            i += 1
            
        return -heapq.heappop(maxH) 
        