import heapq
class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        
        
        htbl = {}   #hash-table
        hp = []     #heap
        
        for val in nums:
            htbl[val] = htbl.get(val, 0) + 1
    
        for key in htbl:
            heapq.heappush(hp, (htbl[key], key))
            if len(hp) > k:
                heapq.heappop(hp)
        print(hp)
        return [x for d,x in hp]
            
        return [htbl]