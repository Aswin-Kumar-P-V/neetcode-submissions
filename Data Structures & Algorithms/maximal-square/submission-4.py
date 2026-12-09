class Solution:
    def maximalSquare(self, matrix: List[List[str]]) -> int:
        m, n = len(matrix), len(matrix[0])
        dp = [[0 for i in range(n)] for j in range(m)]
        max_len = 0
        for r in range(m - 1, -1, -1):
            for c in range(n - 1, -1, -1):
                if matrix[r][c] == "0":
                    continue
                down = right = diag = 0
                if r + 1 < m:
                    down = dp[r + 1][c]
                if c + 1 < n:
                    right = dp[r][c + 1]
                if r + 1 < m and c + 1 < n :
                    diag = dp[r+1][c+1]
                dp[r][c] = 1 + min(right, down, diag)
                max_len = max(max_len, dp[r][c])
        return max_len ** 2