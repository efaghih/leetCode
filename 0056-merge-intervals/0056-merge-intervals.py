class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        
        intervals.sort()
        mrg = [intervals[0].copy()]

        for i in range(1, len(intervals)): 
            s , e = intervals[i][0], intervals[i][1] # start, end

            if mrg[-1][1] >= s:
                mrg[-1][1] = max(mrg[-1][1] , e)

            else:
                mrg.append([s,e])

        return mrg


        