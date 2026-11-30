class Solution:
    def minPathSum(self, grid: List[List[int]]) -> int:
        rows, cols = len(grid), len(grid[0])

        for r in range(rows - 1, -1, -1):
            for c in range(cols - 1, -1, -1):
                if r == rows -1 and c == cols -1:
                    continue
                down = right = float("inf")
                if r + 1 < rows:
                    down = grid[r][c] + grid[r+1][c]
                if c + 1 < cols:
                    right = grid[r][c] + grid[r][c + 1]
                grid[r][c] = min(down, right)
        
        return grid[0][0]