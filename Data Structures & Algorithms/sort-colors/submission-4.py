class Solution:
    def sortColors(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        countMap = [0] * 3
        for num in nums:
            countMap[num] += 1
        i = 0
        for j in range(len(nums)):
            while i < 3 and countMap[i] == 0:
                i += 1
            nums[j] = i
            countMap[i] -= 1
        
        