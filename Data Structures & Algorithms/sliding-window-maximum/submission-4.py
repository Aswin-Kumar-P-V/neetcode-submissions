class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        l = 0
        res = []
        q = deque() #index, value
        for r in range(len(nums)):
            while q and nums[r] > q[-1][-1]:
                q.pop()
            
            q.append([r, nums[r]])

            if q and q[0][0] < l:
                q.popleft()
            
            if r - l + 1 == k:
                res.append(q[0][-1])
                l += 1
        return res