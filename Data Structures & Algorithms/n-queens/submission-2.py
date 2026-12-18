class Solution:
    def solveNQueens(self, n: int) -> List[List[str]]:
        rows = set()
        cols = set()
        posD = set()
        negD = set()
        board = [["."] * n for i in range(n)]
        res = []

        def dfs(r):
            if r == n:
                copy = ["".join(row) for row in board]
                res.append(copy)
                return
            
            for c in range(n):
                if c in cols or r in rows or (r + c) in posD or (r-c) in negD:
                    continue
                board[r][c] = "Q"
                cols.add(c)
                rows.add(r)
                posD.add((r+c))
                negD.add((r-c))
                dfs(r + 1)
                board[r][c] = "."
                cols.remove(c)
                rows.remove(r)
                posD.remove((r+c))
                negD.remove((r-c))
        dfs(0)
        return res
