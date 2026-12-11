class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        currSum = res = 0
        state = {0 : 1}
        for num in nums:
            currSum += num
            compliment = currSum - k
            res += state.get(compliment, 0)
            state[currSum] = 1 + state.get(currSum, 0)
        return res