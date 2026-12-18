class Solution:
    def splitArray(self, nums: List[int], k: int) -> int:

        def isPossible(target):
            currSum = 0
            subArrays = 0
            for num in nums:
                currSum += num
                if currSum > target:
                    currSum = num
                    subArrays += 1
            return subArrays + 1 <= k

        l, r = max(nums), sum(nums)
        while l < r:
            mid = l + (r -l) // 2
            if isPossible(mid):
                r = mid
            else:
                l = mid + 1
        return r