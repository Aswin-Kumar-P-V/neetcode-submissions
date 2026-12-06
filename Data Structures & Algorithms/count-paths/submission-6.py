class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        dp = [[None for i in range(n)] for j in range(m)]
        dp[m-1][n-1] = 1
        def dfs(r, c):
            if r < 0 or r >= m or c < 0 or c >= n:
                return 0
            if dp[r][c] != None:
                return dp[r][c]
            down = dfs(r + 1, c)
            right = dfs(r , c + 1)
            dp[r][c] = down + right
            return dp[r][c]
        return dfs(0, 0)