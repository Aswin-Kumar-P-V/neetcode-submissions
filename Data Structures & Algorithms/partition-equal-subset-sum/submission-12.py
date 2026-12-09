class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        total = sum(nums)
        if total % 2 != 0:
            return False
        target = total // 2
        cache = {0}
        for num in nums:
            tempCache = cache.copy()
            for t in cache:
                if t + num == target:
                    return True
                tempCache.add(t)
                tempCache.add(t + num)
            cache=tempCache
        return False