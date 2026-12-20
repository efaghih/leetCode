class Solution:
    def findRedundantConnection(self, edges: list[list[int]]) -> list[int]:
        n = len(edges)
        parent = list(range(n + 1))      # nodes are 1..n, index 0 is not used

        def find(x):
            while x != parent[x]:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        def union(x,y):
            
            rx, ry = find(x), find(y)
            if rx == ry:                 # already connected
                return False
            parent[ry] = rx              # join the two groups

            return True

        for u,v in edges:
            if not union(u,v):
                return [u,v]