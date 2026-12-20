class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        dp = [None for i in range(amount + 1)]
        dp[0] = 0
        def dfs(a):
            if dp[a] != None:
                return dp[a]
            res = float("inf")
            for c in coins:
                if a - c >= 0:
                    res = min(res,1 + dfs(a - c))
            dp[a] = res
            return dp[a]
        res = dfs(amount)
        return res if res != float("inf") else -1