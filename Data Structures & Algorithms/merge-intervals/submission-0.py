class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        intervals.sort()
        res = [intervals[0]]

        for currStart, currEnd in intervals[1:]:
            lastEnd = res[-1][1]

            if currStart <= lastEnd:
                res[-1][1] = max(currEnd, lastEnd)
            else:
                res.append([currStart, currEnd])
        return res