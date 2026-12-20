class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        count = defaultdict(int)
        l = res = 0
        maxF = 0
        for r in range(len(s)):
            count[s[r]] += 1
            maxF = max(count[s[r]], maxF)
            while l < r and r - l + 1 - maxF > k:
                count[s[l]] -= 1
                l += 1
            res = max(res, r - l + 1)
        return res