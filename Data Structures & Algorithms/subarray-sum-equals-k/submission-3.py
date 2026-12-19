class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        prefixCount = defaultdict(int)
        currSum = res = 0
        prefixCount[0] = 1
        for num in nums:
            currSum += num
            remaining = currSum - k
            res += prefixCount[remaining]
            prefixCount[currSum] += 1
        return res