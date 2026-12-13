class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        count = Counter(tasks)
        maxHeap = [-i for i in count.values()]
        heapq.heapify(maxHeap)
        q = deque()
        time = 0
        while maxHeap or q:
            time += 1
            if maxHeap:
                count = heapq.heappop(maxHeap)
                count += 1
                if count != 0:
                    q.append([count, time + n])
            if q and q[0][-1] == time:
                count = q.popleft()
                heapq.heappush(maxHeap, count[0])
        return time