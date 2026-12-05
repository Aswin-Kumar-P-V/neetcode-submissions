class Solution:
    def longestPalindrome(self, s: str) -> str:
        resStart = 0
        resLength = 0
        def palindrome(l, r):
            nonlocal resStart, resLength

            while l >= 0 and r < len(s) and s[l] == s[r]:
                if (r - l + 1) > resLength:
                    resStart = l
                    resLength = r - l + 1
                l -= 1
                r += 1
        
        for i in range(len(s)):
            l, r = i, i
            palindrome(l,r)

            l, r = i ,i + 1
            palindrome(l, r)
        
        return s[resStart :resStart + resLength]
        
            