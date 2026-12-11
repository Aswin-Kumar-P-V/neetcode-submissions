class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        res = 0
        currSubString = set()
        l = 0
        for r in range(len(s)):
            while s[r] in currSubString:
                currSubString.remove(s[l])
                l += 1
            currSubString.add(s[r])
            res = max(res, len(currSubString))
        return res