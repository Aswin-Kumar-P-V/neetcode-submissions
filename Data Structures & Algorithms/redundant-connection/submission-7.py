class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        n = len(edges)
        parent = [i for i in range(n + 1)]
        size = [1 for i in range(n + 1)]

        def find(x):
            while x != parent[x]:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x
        
        def union(x1, x2):
            p1, p2 = find(x1), find(x2)
            if p1 == p2:
                return False
            if size[p1] >= size[p2]:
                parent[p2] = p1
                size[p1] += size[p2]
            else:
                parent[p1] = p2
                size[p2] += size[p1]
            return True
        for e1, e2 in edges:
            if not union(e1, e2):
                return [e1, e2]
