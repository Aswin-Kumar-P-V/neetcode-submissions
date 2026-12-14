class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        res = []
        subset = []
        idxSet = set()

        def dfs():
            if len(subset) == len(nums):
                res.append(subset.copy())
                return
            
            for j in range(len(nums)):
                if j in idxSet:
                    continue
                subset.append(nums[j])
                idxSet.add(j)
                dfs()
                subset.pop()
                idxSet.remove(j)
        dfs()
        return res