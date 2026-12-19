from collections import defaultdict
class Solution:
    def validPath(self, n: int, edges: list[list[int]], source: int, destination: int) -> bool:
        # if source == destination:   #not necessary but saves time!
        #     return True
        
        # graph = defaultdict(list)

        # for u, v in edges:
        #     graph[u].append(v)
        #     graph[v].append(u)
        
        
        # visited = {source}
        # stk = [source]

        # while stk:
        #     node = stk.pop()
        #     if node == destination:
        #         return True
        #     for nbr in graph[node]:
        #         if nbr not in visited:
        #             visited.add(nbr)
        #             stk.append(nbr)                    
        # return False



        #another approach: Union-find:

        parent = list(range(n))

        def find(x):
            while x != parent[x]:
                parent[x] = parent[parent[x]]

                x = parent[x]

            return x

        
        def union(x,y):
            rx = find(x)  #root of x
            ry = find(y)  #root of y

            if rx == ry:
                return False
            
            parent[ry] = rx

            return True
        

        for u,v in edges:
            union(u,v)

        return find(source) == find(destination)