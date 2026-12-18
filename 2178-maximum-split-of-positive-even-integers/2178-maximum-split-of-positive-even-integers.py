class Solution:
    def maximumEvenSplit(self, finalSum: int) -> list[int]:
        
        if finalSum % 2 != 0:
            return []

        i = 4
        evens = [2]
        pos = 0
        curr_sum = 2
        while curr_sum < finalSum :
            
            if curr_sum + i > finalSum:
                evens.pop()
                curr_sum -= i-2
            
            evens.append(i)
            curr_sum += i
                

            i += 2
        
        return evens
