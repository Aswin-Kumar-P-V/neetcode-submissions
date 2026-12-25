class Solution:
    def canJump(self, nums: List[int]) -> bool:
        goal = len(nums) - 1
        cache = [None] * (goal +1)
        cache[goal] = True
        def backtracking(i):
            if cache[i] != None:
                return cache[i]
            if nums[i] == 0:
                cache[i] = False
                return cache[i]
            cache[i] = False
            for j in range(i + 1, i + nums[i] + 1):
                if backtracking(j):
                    cache[i] = True
                    return cache[i]
            return cache[i]
        return backtracking(0)
