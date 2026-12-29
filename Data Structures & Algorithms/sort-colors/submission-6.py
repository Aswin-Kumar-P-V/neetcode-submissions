class Solution:
    def sortColors(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        colourCount = [0] * 3
        for num in nums:
            colourCount[num] += 1
        colour = 0
        for i in range(len(nums)):
            while colourCount[colour] == 0:
                colour += 1
            nums[i] = colour
            colourCount[colour] -= 1