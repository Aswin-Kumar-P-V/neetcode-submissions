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
            for currW, currT in adjList[s]:
                if currT not in visited:
                    heapq.heappush(minHeap, [currW+w, currT])
        return time if len(visited) == n else -1
   