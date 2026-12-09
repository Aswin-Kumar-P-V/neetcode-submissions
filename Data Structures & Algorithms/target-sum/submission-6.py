class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:
        cache = defaultdict(int)
        cache[0] = 1
        for num in nums:
            tempCache = defaultdict(int)
            for sum, count in cache.items():
                tempCache[sum + num] += count
                tempCache[sum - num] += count
            cache = tempCache
        return tempCache[target]
                