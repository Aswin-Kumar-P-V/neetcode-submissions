class Solution:
    def sortColors(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        countMap = [0] * 3
        for num in nums:
            countMap[num] += 1
        colour = 0
        for j in range(len(nums)):
            while countMap[colour] == 0:
                colour += 1
            nums[j] = colour
            countMap[colour] -= 1
        
        