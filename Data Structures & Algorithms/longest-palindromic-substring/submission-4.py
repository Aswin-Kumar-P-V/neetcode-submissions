class Solution:
    def longestPalindrome(self, s: str) -> str:
        resStart = 0
        resLength = 0
        def subLongestPalindrome(l, r):
            nonlocal resLength, resStart
            while l >= 0 and r < len(s) and s[l] == s[r]:
                if r - l + 1 > resLength:
                    resStart = l
                    resLength = r - l + 1
                l -= 1
                r += 1
        for i in range(len(s)):
            subLongestPalindrome(i, i)
            subLongestPalindrome(i, i + 1)
        return s[resStart:resStart+resLength]