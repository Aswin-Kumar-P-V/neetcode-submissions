class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        tails = [nums[0]]
        for i, num in enumerate(nums):
            if num > tails[-1]:
                tails.append(num)
            else:
                l, r = 0, len(tails) - 1
                while l < r:
                    mid = l + (r -l) // 2
                    if tails[mid] >= num:
                        r = mid
                    else:
                        l = mid + 1
                tails[r] = num
        return len(tails)
    
    