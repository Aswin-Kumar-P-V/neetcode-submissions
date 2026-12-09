class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:
        cache = {}
        def dfs(i, currSum):
            if i == len(nums):
                if currSum == target:
                    return 1
                return 0
            if (i, currSum) in cache:
                return cache[(i, currSum)]
            add = dfs(i + 1, currSum + nums[i])
            sub = dfs(i + 1, currSum - nums[i])
            cache[(i, currSum)] = add + sub
            return cache[(i, currSum)]
        return dfs(0, 0)
            