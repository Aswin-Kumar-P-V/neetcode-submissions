class Solution:
    def numDecodings(self, s: str) -> int:
        n = len(s)
        prev1 = 1
        prev2 = 0
        res = 0
        for i in range(n - 1, -1, -1):
            if s[i] == "0":
                res = 0
            else:
                res = prev1
                if i + 1 < n and 10 <= int(s[i: i + 2]) <= 26:
                    res += prev2
            prev2 = prev1
            prev1 = res
        return res