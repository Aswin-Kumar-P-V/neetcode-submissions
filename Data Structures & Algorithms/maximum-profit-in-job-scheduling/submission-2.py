class Solution:
    def jobScheduling(self, startTime: List[int], endTime: List[int], profit: List[int]) -> int:
        intervals = sorted(zip(startTime, endTime, profit))
        cache = {}

        def dfs(i):
            if i == len(intervals):
                return 0
            if i in cache:
                return cache[i]
            exclude = dfs(i + 1)

            l, r = i + 1, len(intervals)
            while l < r:
                mid = l + (r - l) // 2
                if intervals[i][1] <= intervals[mid][0]:
                    r = mid
                else:
                    l = mid + 1
            j = r
            
            include = intervals[i][-1] + dfs(j)
            cache[i] = max(include, exclude)
            return cache[i]
        
        return dfs(0)