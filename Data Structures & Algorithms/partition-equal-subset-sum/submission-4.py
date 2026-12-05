class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        total = sum(nums)
        if total % 2 != 0:
            return False
        cache = {0}
        target = total // 2
        for i in range(0, len(nums)):
            tempCache = set()
            for t in cache:
                if nums[i] == target or  t + nums[i] == target:
                    return True
                tempCache.add(t + nums[i])
                tempCache.add(t)
            cache = tempCache
        
        return False
