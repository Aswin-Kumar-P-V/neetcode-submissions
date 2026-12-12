class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if t == "":
            return ""
        countT = Counter(t)
        have, need = 0, len(countT)
        countS = defaultdict(int)
        resLen = float("inf")
        resStart = l = 0
        
        for r in range(len(s)):
            countS[s[r]] += 1
            if s[r] in countT and countS[s[r]] == countT[s[r]]:
                have += 1
            
            while have == need:
                if r - l + 1 < resLen:
                    resStart = l
                    resLen = r - l + 1
                countS[s[l]] -= 1
                if s[l] in countT and countS[s[l]] < countT[s[l]]:
                    have -= 1
                l += 1
        return s[resStart : resStart + resLen] if resLen != float("inf") else ""