class Solution:
    def maximalSquare(self, matrix: List[List[str]]) -> int:
        rows, cols = len(matrix), len(matrix[0])
        cache = {}

        def dfs(r, c):
            if r >= rows or c >= cols or matrix[r][c] == "0":
                return 0
            if (r, c) in cache:
                return cache[(r,c)]
            res = 0
            right = dfs(r + 1, c)
            down = dfs(r, c + 1)
            diag = dfs(r + 1, c + 1)
            res = 1 + min(right, down, diag)
            cache[(r,c)] = res
            return cache[(r,c)]
        maxS = 0
        for r in range(rows):
            for c in range(cols):
                if matrix[r][c] == "1":
                    maxS = max(maxS,dfs(r, c))
        return maxS * maxS