from collections import deque, defaultdict

class Solution:
    def eventualSafeNodes(self, graph: list[list[int]]) -> list[int]:
        
        n = len(graph)
        outdeg = [0] * n
        rev = defaultdict(list)


        for i in range(n):
            outdeg[i] = len(graph[i])

            for v in graph[i]:
                rev[v].append(i)

        q = deque()
        
        for i in range(n):
            if outdeg[i] == 0:
                q.append(i)

        while q:
            node = q.popleft()
            #we don't need any order list here!

            for prev in rev[node]: #prev node
                outdeg[prev] -= 1
                if outdeg[prev] == 0:
                    q.append(prev)

        
        return [i for i in range(n) if outdeg[i] == 0]