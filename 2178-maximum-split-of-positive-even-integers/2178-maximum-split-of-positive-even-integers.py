class Solution:
    def maximumEvenSplit(self, finalSum: int) -> list[int]:
        
        if finalSum % 2 != 0:
            return []

        i = 2
        evens = []
        
        while finalSum >= i:
            evens.append(i)
            finalSum -= i
            i += 2
        
        evens[-1] += finalSum
        return evens
