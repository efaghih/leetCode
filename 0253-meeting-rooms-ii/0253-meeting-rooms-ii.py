class Solution:
    def minMeetingRooms(self, intervals: list[list[int]]) -> int:
        
        intervals.sort(key=lambda x: x[0])
        le_room = [intervals[0][1]]   #last_end_room


        for i in range(1, len(intervals)):
            s,e = intervals[i]
            j = 0
            while j < len(le_room) and s < le_room[j]:
                j += 1
                
            if j == len(le_room): #that means this intervals need new room!
                le_room.append(e)
            
            else:  #cab be placed in room j -> update needed
                le_room[j] = e
        
        return len(le_room)