class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        sum = 0
        for num in nums:
            sum += num
        if sum % 2 != 0:
            return False
        target = sum // 2
        
        def dfs(i, sum):
            if sum == target:
                return True
            
            if i == len(nums) or sum > target:
                return False
            
            for j in range(i, len(nums)):
                if sum + nums[j] > target:
                    continue
                if dfs(j + 1, sum + nums[j]):
                    return True
            return False
        
        return dfs(0, 0)
        