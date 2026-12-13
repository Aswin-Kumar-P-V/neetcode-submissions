class Solution:
    def longestStrChain(self, words: List[str]) -> int:
        words.sort(key = lambda w : -len(w))
        word_idx = {w : i for i, w in enumerate(words)}
        dp = {}
        def dfs(i):
            if i in dp:
                return dp[i]
            res = 1
            for j in range(len(words[i])):
                w = words[i]
                nextW = w[:j] + w[j + 1:]
                if nextW in word_idx:
                    res = max(res, 1 + dfs(word_idx[nextW]))
            dp[i] = res
            return dp[i]

        for i in range(len(words)):
            dfs(i)
        return max(dp.values())
        