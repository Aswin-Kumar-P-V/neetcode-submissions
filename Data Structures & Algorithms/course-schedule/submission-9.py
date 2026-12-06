class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        prereqMap = {c : [] for c in range(numCourses)}
        for crs, pre in prerequisites:
            prereqMap[crs].append(pre)
        visited = set()
        def dfs(crs):
            if crs in visited:
                return False
            if prereqMap[crs] == []:
                return True
            visited.add(crs)
            for neigh in prereqMap[crs]:
                if not dfs(neigh):
                    return False
            prereqMap[crs] = []
            visited.remove(crs)
            return True
        for c in range(numCourses):
            if not dfs(c):
                return False
        return True