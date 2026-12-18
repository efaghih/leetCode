class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        
        intervals.sort()
        mrg = [intervals[0]]
        pos = 0
        for i in range (1, len(intervals)):
            if intervals[i] != None:
                if mrg[pos][1] >= intervals[i][1]: 
                    continue
                
                elif intervals[i][0] <= mrg[pos][1] and intervals[i][1] > mrg[pos][1]:
                    mrg[pos][1] = intervals[i][1]
                    continue
                else:
                    mrg.append(intervals[i])
                    pos+= 1
        return mrg