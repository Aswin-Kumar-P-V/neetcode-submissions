class Solution:
    def maxFrequency(self, nums: List[int], k: int) -> int:
        l = res = total = 0
        nums.sort()
        for r in range(len(nums)):
            total += nums[r]
            while nums[r] * (r - l + 1) > total + k:
                total -= nums[l]
                l += 1
            res = max(r - l + 1, res)
        
        return res