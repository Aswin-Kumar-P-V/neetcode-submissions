class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        res = 0
        sumMap = defaultdict(int)
        sumMap[0] = 1
        currSum = 0
        for num in nums:
            currSum += num
            diff = currSum - k
            res += sumMap[diff]
            sumMap[currSum] += 1
        return res

