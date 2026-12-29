class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        res = nums[0]
        freq = 1
        for i in range(1, len(nums)):
            if freq == 0:
                res = nums[i]
            if nums[i] == res:
                freq += 1
            else:
                freq -= 1
        return res