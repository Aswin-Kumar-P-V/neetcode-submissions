class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        maxheap = [-s for s in stones]
        heapq.heapify(maxheap)
        while len(maxheap) >= 2:
            a = heapq.heappop(maxheap)
            b = heapq.heappop(maxheap)
            diff = a - b
            if diff != 0:
                heapq.heappush(maxheap, diff)
        return -maxheap[0] if maxheap else 0
        