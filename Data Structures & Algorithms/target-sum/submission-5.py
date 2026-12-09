class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:
        cache = defaultdict(int)
        cache[0] = 1
        for num in nums:
            tempCache = defaultdict(int)
            for sum, count in cache.items():
                curr = sum + num
                tempCache[curr] = tempCache[curr] + count
                curr = sum - num
                tempCache[curr] = tempCache[curr] + count
            cache = tempCache
        return tempCache[target]
                