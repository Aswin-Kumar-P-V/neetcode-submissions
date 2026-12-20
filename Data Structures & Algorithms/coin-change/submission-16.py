class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        cache = {}
        def dfs(i, a):
            if a == 0:
                return 0
            if i >= len(coins) or a < 0:
                return float("inf")
            if (i, a) in cache:
                return cache[(i, a)]
            include = 1 + dfs(i, a - coins[i])
            exclude = dfs(i + 1, a)
            cache[(i, a)] = min(include, exclude)
            return cache[(i, a)]
        res = dfs(0, amount)
        return res if res != float("inf") else -1
        