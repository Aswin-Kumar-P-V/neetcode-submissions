class Solution:
    def numDecodings(self, s: str) -> int:
        n = len(s)
        dp = [None] * (n + 1)
        dp[n] = 1
        def dfs(i):
            if dp[i] != None:
                return dp[i] 
            if s[i] == "0":
                return 0
            else:
                res = dfs(i + 1)
                if i + 1 < len(s) and 10 <= int(s[i:i+2]) <= 26:
                    res += dfs(i + 2)
                dp[i] = res
            return res
        return dfs(0)