class Solution:
    def longestPalindromeSubseq(self, s: str) -> int:
        cache = {}
        def dfs(i, j):
            if i < 0 or j == len(s):
                return 0
            res = 0
            if (i, j) in cache:
                return cache[(i, j)]
            if s[i] == s[j]:
                length = 1 if i == j else 2
                res = length + dfs(i - 1, j + 1)
            else:
                res = max(dfs(i - 1, j), dfs(i, j + 1))
            cache[(i, j)] = res
            return cache[(i, j)]
        res = 0
        for i in range(len(s)):
            res = max(res, dfs(i, i), dfs(i, i + 1))
        return res