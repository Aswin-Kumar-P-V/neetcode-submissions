class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        currSum = res = 0
        state = defaultdict(int)
        state[0] = 1
        for num in nums:
            currSum += num
            compliment = currSum - k
            res += state[compliment]
            state[currSum] += 1
        return res