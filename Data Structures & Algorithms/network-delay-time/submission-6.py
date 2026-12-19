class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        adjList = defaultdict(list)
        for s, t, w in times:
            adjList[s].append([w, t])

        minHeap = [[0, k]]
        time = 0
        visited = set()
        while minHeap:
            w, s = heapq.heappop(minHeap)
            if s in visited:
                continue
            visited.add(s)
            time = max(time, w)
            for currW, t in adjList[s]:
                if t not in visited:
                    heapq.heappush(minHeap, [w + currW,t])
        return time if len(visited) == n else -1