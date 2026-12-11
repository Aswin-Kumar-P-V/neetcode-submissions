class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        numSet = set(nums)
        res = 0
        for num in nums:
            if not num - 1 in numSet:
                curr = num
                longest = 1
                while curr + 1 in numSet:
                    longest += 1
                    curr = curr + 1
                res = max(res, longest)
        return res