class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        res = None
        freq = 0
        for num in nums:
            if freq == 0:
                res = num
            if num == res:
                freq += 1
            else:
                freq -= 1
        return res