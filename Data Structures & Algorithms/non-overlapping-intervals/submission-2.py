class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        intervals.sort(key = lambda x : x[0])
        result = [intervals[0]]

        for interval in intervals:
            if(result[-1][1] <= interval[0]):
                result.append(interval)
            elif(interval[1] <= result[-1][1]):
                result[-1] = interval
            else:
                continue
        
        return len(intervals) - len(result)