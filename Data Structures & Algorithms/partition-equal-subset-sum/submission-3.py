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
            
            if i >= len(nums) or currSum > target:
                return False
            if (i, currSum) in cache:
                return cache[(i, currSum)]
            for j in range(i, len(nums)):
                if currSum + nums[j] > target:
                    continue
                if dfs(j + 1, currSum + nums[j]):
                    cache[(i, currSum)] = True
                    return True
            cache[(i, currSum)] = False
            return False
        return dfs(0, 0)