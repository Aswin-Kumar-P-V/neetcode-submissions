class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        currMin = 1
        currMax = 1
        res = nums[0]
        for num in nums:
            temp = currMax * num
            currMax = max(num, currMax * num, currMin * num)
            currMin = min(num, temp, currMin * num)
            res = max(res, currMax)
        
        return res