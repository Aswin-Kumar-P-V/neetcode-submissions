class Solution:
    def minDistance(self, word1: str, word2: str) -> int:
        m, n = len(word1), len(word2)
        dp = [[None for i in range(n + 1)] for j in range(m + 1)]
        for r in range(m + 1):
            dp[r][n] = m - r
        for c in range(n + 1):
            dp[m][c] = n - c

        def dfs(i, j):
            if dp[i][j] != None:
                return dp[i][j]
            res = 0
            if word1[i] == word2[j]:
                dp[i][j] = dfs(i + 1, j + 1)
                return dp[i][j]
            insert = dfs(i, j + 1)
            replace = dfs(i + 1, j + 1)
            delete = dfs(i + 1, j)
            dp[i][j] = 1 + min(insert, delete, replace)
            return dp[i][j] 
        return dfs(0, 0)