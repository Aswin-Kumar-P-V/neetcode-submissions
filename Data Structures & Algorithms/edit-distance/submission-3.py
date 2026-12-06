class Solution:
    def minDistance(self, word1: str, word2: str) -> int:
        m, n = len(word1), len(word2)
        dp = [[None for i in range(n + 1)] for j in range(m + 1)]
        for r in range(m + 1):
            dp[r][n] = m - r
        for c in range(n + 1):
            dp[m][c] = n - c
        
        for r in range(m - 1, -1, -1):
            for c in range(n - 1, -1,-1):
                if word1[r] == word2[c]:
                    dp[r][c] = dp[r +1][c + 1]
                else:
                    dp[r][c] = 1 + min(dp[r+1][c+1], dp[r+1][c], dp[r][c+1])
        return dp[0][0]