class Solution:
    def findCircleNum(self, isConnected: List[List[int]]) -> int:
        parent = list(range(len(isConnected[0])))

        def find (x):
            while x != parent[x]:
                parent[x] = parent[parent[x]]
                x = parent[x]

            return x


        def union(x, y):
            rx = find(x)
            ry = find(y)

            if rx == ry:
                return False
            
            parent[ry] = rx

            return True

        
        n = len(isConnected[0])
        for u in range(n):
            for v in range(u + 1, n):  # upper triangle only
                if isConnected[u][v] != 0:
                    union(u,v)
        cnt = 0
        for i in range(n):
            if parent[i] == i:
                cnt += 1
        return cnt