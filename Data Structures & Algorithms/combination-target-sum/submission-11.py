class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        nums.sort()
        res = []
        subset = []
        def dfs(i, currSum):
            if currSum == target:
                res.append(subset.copy())
                return
            for j in range(i, len(nums)):
                if currSum + nums[i] > target:
                    return
                subset.append(nums[j])
                dfs(j, currSum + nums[j])
                subset.pop()
        dfs(0, 0)
        return res
        