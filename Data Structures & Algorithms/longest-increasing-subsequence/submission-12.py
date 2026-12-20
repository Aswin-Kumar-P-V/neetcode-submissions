class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        tails = [nums[0]]
        for i in range(1, len(nums)):
            if nums[i] > tails[-1]:
                tails.append(nums[i])
            else:
                l, r = 0, len(tails) - 1
                while l < r :
                    mid = l + (r - l) // 2
                    if tails[mid] >= nums[i]:
                        r = mid
                    else:
                        l = mid +  1
                tails[r] = nums[i]
        return len(tails)
        