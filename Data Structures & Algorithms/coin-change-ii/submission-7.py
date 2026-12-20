class Solution:
    def change(self, amount: int, coins: List[int]) -> int:
        cache = {}
        def dfs(i, a):
            if a == 0:
                return 1
            if i == len(coins) or a < 0:
                return 0
            if (i,a) in cache:
                return cache[(i,a)]
            cache[(i,a)] = 0
            include = dfs(i, a - coins[i])
            exclude = dfs(i + 1, a)
            cache[(i,a)] = max(cache[(i,a)], include + exclude)
            return cache[(i,a)]
        return dfs(0, amount)
        