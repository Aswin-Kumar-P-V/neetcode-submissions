class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        total = sum(nums)
        if total % 2 != 0:
            return False
        target = total // 2
        cache = {0}

        for i in range(len(nums)):
            tempCache = set()
            for t in cache:
                if t + nums[i] == target:
                    return True
                tempCache.add(t)
                tempCache.add(t + nums[i])
            cache = tempCache
        return False