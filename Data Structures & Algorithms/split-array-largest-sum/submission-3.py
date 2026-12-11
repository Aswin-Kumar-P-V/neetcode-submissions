class Solution:
    def splitArray(self, nums: List[int], k: int) -> int:

        def canSplit(largest):
            currSum = 0
            subArray = 0
            for num in nums:
                currSum += num
                if currSum > largest:
                    subArray += 1
                    currSum = num
            return subArray + 1 <= k
        
        l = max(nums)
        r = sum(nums)
        res = r
        while l <= r:
            mid = l + (r -l) // 2
            if canSplit(mid):
                res = mid
                r = mid - 1
            else:
                l = mid + 1
        return res
