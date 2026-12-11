class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        def getIdx(ch):
            return ord(ch) - ord("a")
        if len(s1) > len(s2):
            return False
        s1C = [0] * 26
        s2C = [0] * 26
        for i in range(len(s1)):
            s1C[getIdx(s1[i])] += 1
            s2C[getIdx(s2[i])] += 1
        matches = 0
        for i in range(26):
            if s1C[i] == s2C[i]:
                matches += 1
        l = 0
        for r in range(len(s1), len(s2)):
            if matches == 26:
                return True
            
            rIdx = getIdx(s2[r])
            s2C[rIdx] += 1

            if s2C[rIdx] == s1C[rIdx]:
                matches += 1
            elif s2C[rIdx] - 1 == s1C[rIdx]:
                matches -= 1
            
            lIdx = getIdx(s2[l])
            s2C[lIdx] -= 1
            
            if s2C[lIdx] == s1C[lIdx]:
                matches += 1
            elif s2C[lIdx] + 1 == s1C[lIdx]:
                matches -= 1
            l += 1
        return matches == 26