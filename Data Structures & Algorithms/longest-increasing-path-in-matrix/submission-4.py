class Solution:
    def longestIncreasingPath(self, matrix: List[List[int]]) -> int:
        rows, cols = len(matrix), len(matrix[0])
        directions = [[1, 0], [0, 1], [-1, 0], [0, -1]]
        cache = {}
        def dfs(r, c, prev):
            if r < 0 or c < 0 or r >= rows or c >= cols or prev >= matrix[r][c]:
                return 0
            if (r, c) in cache:
                return cache[(r, c)]
            res = 1
            for rd, cd in directions:
                res = max(res, 1 + dfs(r + rd, c + cd, matrix[r][c]))
            cache[(r, c)] = res
            return cache[(r, c)]
        longest = 0
        for r in range(rows):
            for c in range(cols):
                longest = max(longest, dfs(r, c, float("-inf")))
        return longest