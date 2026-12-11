class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        l = res = maxF = 0
        freqM = defaultdict(int)
        for r in range(len(s)):
            freqM[s[r]] += 1
            maxF = max(maxF, freqM[s[r]])

            while r - l + 1 - maxF > k:
                freqM[s[l]] -= 1
                l += 1
            res = max(res, r - l + 1)
        return res