class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        amounts = [-1] * (amount + 1)
        amounts[0] = 0
        def dfs(a):
            if amounts[a] != -1:
                return amounts[a]
            
            res = float("inf")

            for c in coins:
                if a - c >= 0:
                    res = min(res, 1 + dfs(a - c))
            amounts[a] = res
            return res
        
        ans = dfs(amount)
        return ans if ans != float("inf") else -1