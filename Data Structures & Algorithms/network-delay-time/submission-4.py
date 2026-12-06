class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        adjList = defaultdict(list)
        for s, t, w in times:
            adjList[s].append([w, t])
        visited = set()
        min_heap = []
        min_heap.append([0, k])
        res = 0
        while min_heap:
            w, t = heapq.heappop(min_heap)
            if t in visited:
                continue
            res= max(res, w)
            visited.add(t)
            for currW, n1 in adjList[t]:
                if n1 not in visited:
                    heapq.heappush(min_heap, [w + currW, n1])
        return res if len(visited) == n else -1