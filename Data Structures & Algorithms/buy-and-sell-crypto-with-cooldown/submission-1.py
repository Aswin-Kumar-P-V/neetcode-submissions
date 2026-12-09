class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        cache = {}
        profit = 0
        def dfs(i, holding):
            if i >= len(prices):
                return 0
            if (i, holding) in cache:
                return cache[(i, holding)]
            cooldown = dfs(i + 1, holding)
            if not holding:
                buy = dfs(i + 1, True) - prices[i]
                cache[(i, holding)]= max(buy, cooldown)
            else:
                sell = dfs(i + 2, False) + prices[i]
                cache[(i, holding)]= max(sell, cooldown)
            return cache[(i, holding)]
        return dfs(0, False)
