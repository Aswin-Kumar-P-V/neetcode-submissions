class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        adjList = defaultdict(list)
        for cr, pre in prerequisites:
            adjList[cr].append(pre)
        
        visited = set()

        def dfs(crs):
            if crs in visited:
                return False
            if adjList[crs] == []:
                return True
            visited.add(crs)
            for neigh in adjList[crs]:
                if not dfs(neigh):
                    return False
            visited.remove(crs)
            adjList[crs] = []
            return True
        
        for c in range(numCourses):
            if not dfs(c):
                return False
        return True
        