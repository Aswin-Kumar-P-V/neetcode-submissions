class Solution:
    def splitArray(self, nums: List[int], k: int) -> int:
        def canSplit(sum):
            currSum = subArray = 0
            for n in nums:
                currSum += n
                if currSum > sum:
                    currSum = n
                    subArray += 1
            return subArray + 1 <= k 
        
        res = 0
        l, r = max(nums), sum(nums)
        while l <= r:
            mid = l + (r -l) // 2
            if canSplit(mid):
                res = mid
                r = mid - 1
            else:
                l = mid + 1
        return res