class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        cache = {}
        def dfs(i, prev):
            if i == len(nums):
                return 0
            if (i, prev) in cache:
                return cache[(i, prev)]
            include = 0
            if prev == float("-inf") or nums[i] > prev:
                include = 1 + dfs(i + 1, nums[i])
            exclude = dfs(i + 1, prev)
            cache[(i, prev)] = max(include, exclude)
            return cache[(i, prev)]
        return dfs(0, float("-inf"))
        