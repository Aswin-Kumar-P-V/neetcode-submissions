class Solution:
    def foreignDictionary(self, words: List[str]) -> str:
        adjList = {c : set() for w in words for c in w}

        for i in range(1, len(words)):
            w1, w2 = words[i-1], words[i]
            minlen = min(len(w1), len(w2))
            if len(w1) > len(w2) and w1[:minlen] == w2[:minlen]:
                return ""
            for j in range(minlen):
                if w1[j] != w2[j]:
                    adjList[w1[j]].add(w2[j])
                    break
        visited = set()
        cycle = set()
        res = []
        def dfs(c):
            if c in cycle:
                return False
            if c in visited:
                return True
            
            cycle.add(c)
            for neigh in adjList[c]:
                if not dfs(neigh):
                    return False
            cycle.remove(c)
            visited.add(c)
            res.append(c)
            return True
        for c in adjList:
            if not dfs(c):
                return ""
        res.reverse()
        return "".join(res)