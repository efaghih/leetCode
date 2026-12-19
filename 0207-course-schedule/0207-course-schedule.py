from collections import defaultdict, deque

class Solution:
    def canFinish(self, numCourses: int, prerequisites: list[list[int]]) -> bool:
        graph = defaultdict(list)
        indeg = [0] * numCourses #indegree arr


        for u, v in prerequisites:
            indeg[u] += 1
            graph[v].append(u)

        
        q = deque()

        for i in range(numCourses):
            if indeg[i] == 0:
                q.append(i)

        order = []

        while q:
            node = q.popleft()
            order.append(node)

            for nxt in graph[node]:       # courses that need `node`
                indeg[nxt] -= 1           # one prerequisite is finished
                if indeg[nxt] == 0:       # no prerequisites left
                    q.append(nxt)         # now we can take it
            
        if len(order) != numCourses:
            return False
        
        return True