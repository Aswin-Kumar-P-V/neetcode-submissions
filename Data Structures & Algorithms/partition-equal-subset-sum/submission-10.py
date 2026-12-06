class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        total = sum(nums)
        if total % 2 != 0:
            return False
        target = total // 2
        cache = {}
        def dfs(i, currSum):
            if currSum == target:
                return True
            if i == len(nums) or currSum > target:
                return False
            if (i, currSum) in cache:
                return cache[(i, currSum)]
            include = dfs(i + 1, currSum + nums[i])
            exclude = dfs(i + 1, currSum)
            cache[(i, currSum)] = include or exclude
            return cache[(i, currSum)]
        return dfs(0, 0)