class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if t == "":
            return ""
        count_t = Counter(t)
        have, need = 0, len(count_t)
        count_s = defaultdict(int)
        l = 0
        res = [-1, -1]
        resLen = float("inf")
        for r in range(len(s)):
            c = s[r]
            count_s[c] += 1
            if c in count_t and count_s[c] == count_t[c]:
                have += 1
            
            while have == need:
                if r - l + 1 < resLen:
                    res[0], res[1] = l, r
                    resLen = r - l + 1
                cL = s[l]
                count_s[cL] -= 1
                if cL in count_t and count_s[cL] < count_t[cL]:
                    have -= 1
                l += 1
        l, r = res
        return s[l:r + 1] if resLen != float("inf") else ""