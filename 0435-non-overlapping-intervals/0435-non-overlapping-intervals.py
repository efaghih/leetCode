class Solution:
    def eraseOverlapIntervals(self, intervals: list[list[int]]) -> int:
        if len(intervals) <2:
            return 0
        
        intervals.sort(key = lambda x: x[1])
        last_end = intervals[0][1]
        removals = 0

        for i in range(1, len(intervals)):  #start, end
            s,e = intervals[i]
            if s < last_end:
                removals += 1
            else:
                last_end = e
        
        return removals

