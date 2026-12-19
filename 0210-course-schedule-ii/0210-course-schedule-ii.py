from collections import deque, defaultdict

class Solution:
    def findOrder(self, numCourses: int, prerequisites: list[list[int]]) -> list[int]:
        
        graph = defaultdict(list)
        indeg = [0] * numCourses

        for u, v in prerequisites:
            graph[v].append(u)
            indeg[u] += 1

        q = deque()

        for i in range(numCourses):
            if indeg[i] == 0:
                q.append(i)

        order = []

        while q:
            node = q.popleft()
            order.append(node)

            for nxt in graph[node]:
                indeg[nxt] -= 1
                if indeg[nxt] == 0:
                    q.append(nxt)

        if len(order) != numCourses:
            return []
        
        return order
