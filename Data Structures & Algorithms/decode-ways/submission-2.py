class Solution:
    def numDecodings(self, s: str) -> int:
        n = len(s)
        dfs = [0] * (n + 1)
        dfs[n] = 1
        for i in range(n-1, -1, -1):
            if s[i] == "0":
                dfs[i] = 0
            else:
                dfs[i] = dfs[i + 1]
                if i + 1 < n and 10 <= int(s[i:i+2]) <= 26:
                    dfs[i] += dfs[i + 2]
        return dfs[0]