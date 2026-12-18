class Solution:
    def maximumDetonation(self, bombs: list[list[int]]) -> int:
        n = len(bombs)
        max_cnt = 0

        for start in range(n):
            stk = [start]
            visited = {start}

            while stk:
                i = stk.pop()
                xi, yi, ri = bombs[i]

                for j in range(n):
                    if j not in visited:
                        xj, yj, _ = bombs[j]
                        if (xi - xj) ** 2 + (yi - yj) ** 2 <= ri ** 2:
                            visited.add(j)
                            stk.append(j)

            max_cnt = max(max_cnt, len(visited))

        return max_cnt