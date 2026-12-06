class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        amounts = [None] * (amount + 1)
        amounts[0] = 0
        def dfs(a):
            if amounts[a] != None:
                return amounts[a]
            res = float("inf")
            for coin in coins:
                if a - coin >= 0:
                    res = min(res, 1 + dfs(a - coin))
            amounts[a] = res
            return res
        res = dfs(amount)
        return res if res != float("inf") else -1