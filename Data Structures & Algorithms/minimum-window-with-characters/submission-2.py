class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if t == "":
            return ""
        countT = Counter(t)
        have, need = 0, len(countT)
        window = defaultdict(int)
        res = [-1, -1]
        resLen = float("inf")
        l = 0
        for r in range(len(s)):
            charR = s[r]
            window[charR] += 1
            if charR in countT and window[charR] == countT[charR]:
                have += 1
            
            while have == need:
                if r - l + 1 < resLen:
                    res = [l, r]
                    resLen = r - l + 1
                charL = s[l]
                window[charL] -= 1
                if charL in countT and window[charL] < countT[charL]:
                    have -= 1
                l += 1
        l, r = res
        return s[l: r + 1] if resLen != float("inf") else ""
