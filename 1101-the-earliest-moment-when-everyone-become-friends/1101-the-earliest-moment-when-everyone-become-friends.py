class Solution:
    def earliestAcq(self, logs: list[list[int]], n: int) -> int:
        parent = list(range(n))
        size = [1] * n

        def find(x):
            while x != parent[x]:
                parent[x] = parent[parent[x]]
                x = parent[x]

            return x

        def union(x, y):
            rx = find(x)
            ry = find(y)

            if rx == ry:
                return False

            # Union by size
            if size[rx] < size[ry]:
                rx, ry = ry, rx

            parent[ry] = rx
            size[rx] += size[ry]

            return True

        logs.sort()
        components = n

        for t, u, v in logs:
            if union(u, v):
                components -= 1

                if components == 1:
                    return t

        return -1