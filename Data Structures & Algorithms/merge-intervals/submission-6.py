class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        # intervals.sort(key=lambda x: x[1])
        intervals.sort(key = lambda x:x[0])
        print(intervals)
        newIntervals = []
        newIntervals.append(intervals[0])
        i = 1
        while i < len(intervals):
            if newIntervals[-1][1] >= intervals[i][0]:
            #alr sorted no need to do max and mins, though we couldve saved a sorting iteration and done so
                newIntervals[-1][1] = max(intervals[i][1], newIntervals[-1][1])
                i += 1
                
            else:
                newIntervals.append(intervals[i])
                i += 1
        return newIntervals





