"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        if not intervals:
            return 0

        intervals.sort(key = lambda x : x.start)
        min_heap, res = [intervals[0].end], 1
        for interval in intervals[1:]:
            start, end = interval.start , interval.end
            if(min_heap[0] > start):
                res += 1
            else:
                heapq.heappop(min_heap)
                
            heapq.heappush(min_heap, end)
        
        return res
        

        
        