class Solution:
    def maximalSquare(self, matrix: List[List[str]]) -> int:
        m, n = len(matrix), len(matrix[0])
        dp = [[0 for i in range(n + 1)] for j in range(m + 1)]
        max_len = 0
        for r in range(m - 1, -1, -1):
            for c in range(n - 1, -1, -1):
                if matrix[r][c] == "0":
                    continue
                dp[r][c] = 1 + min(dp[r][c + 1], dp[r + 1][c], dp[r+1][c+1])
                max_len = max(max_len, dp[r][c])
        return max_len ** 2