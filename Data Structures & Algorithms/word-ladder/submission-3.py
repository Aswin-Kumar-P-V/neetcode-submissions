class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
        if endWord not in wordList:
            return 0
        wordList.append(beginWord)
        adjList = defaultdict(list)
        for word in wordList:
            for j in range(len(word)):
                pattern = word[:j] + "*" + word[j + 1:]
                adjList[pattern].append(word)
        visited = set()
        q = deque()
        visited.add(beginWord)
        q.append(beginWord)
        res = 0
        while q:
            l = len(q)
            res += 1
            for i in range(l):
                word = q.popleft()
                if word == endWord:
                    return res
                for j in range(len(word)):
                    pattern = word[:j] + "*" + word[j+1:]
                    for neigh in adjList[pattern]:
                        if neigh in visited:
                            continue
                        visited.add(neigh)
                        q.append(neigh)
        return 0