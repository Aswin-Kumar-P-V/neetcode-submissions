class Solution:
    def longestPalindrome(self, s: str) -> str:
        res = ""
        resLength = 0
        def subLongestPalindrome(l, r):
            nonlocal resLength, res
            while l >= 0 and r < len(s) and s[l] == s[r]:
                if r - l + 1 > resLength:
                    res = s[l: r+ 1]
                    resLength = r - l + 1
                l -= 1
                r += 1
        for i in range(len(s)):
            subLongestPalindrome(i, i)
            subLongestPalindrome(i, i + 1)
        return res