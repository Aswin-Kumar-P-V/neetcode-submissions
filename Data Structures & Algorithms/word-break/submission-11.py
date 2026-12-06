class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        n = len(s)
        dp = [None] * (n + 1)
        dp[n] = True
        def dfs(i):
            if dp[i] is not None:
                return dp[i]
            
            for word in wordDict:
                w = len(word)
                if i + w > n:
                    continue
                if s[i : i + w] == word:
                    if dfs(i + w):
                        dp[i] = True
                        return True
            dp[i] = False
            return False
        return dfs(0)