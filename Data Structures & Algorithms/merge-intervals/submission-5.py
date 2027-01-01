class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        intervals.sort(key=lambda x: x[1])
        intervals.sort(key = lambda x:x[0])
        print(intervals)
        newIntervals = []
        i = 0
        while i < len(intervals):
            #there is an overlap, merge
            if newIntervals == []:
                if i == len(intervals) - 1:
                    newIntervals.append(intervals[-1])
                    break
                if intervals[i][1] >= intervals[i+1][0]:
                #alr sorted no need to do max and mins, though we couldve saved a sorting iteration and done so
                    newIntervals.append([min(intervals[i][0],intervals[i+1][0]), max(intervals[i + 1][1], intervals[i][1])])
                    i += 2
                else:
                    newIntervals.append(intervals[i])
                    i += 1
            else:
                if newIntervals[-1][1] >= intervals[i][0]:
                #alr sorted no need to do max and mins, though we couldve saved a sorting iteration and done so
                    newIntervals[-1][1] = max(intervals[i][1], newIntervals[-1][1])
                    i += 1
                 
                else:
                    newIntervals.append(intervals[i])
                    i += 1
        return newIntervals





