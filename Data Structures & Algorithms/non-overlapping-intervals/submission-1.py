class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        intervals.sort()
        res = 0
        end = intervals[0][-1]
        for i in range(1, len(intervals)):
            currS, currE = intervals[i]
            if end > currS:
                res += 1
                end = min(end, currE)
            else:
                end = currE
        return res

