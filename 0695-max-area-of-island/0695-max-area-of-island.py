class Solution:
    def maxAreaOfIsland(self, grid: list[list[int]]) -> int:

        rows = len(grid)
        cols = len(grid[0])

        stk = []
        dirr = [(0,1), (0,-1), (-1,0), (1,0)]
        maxx = 0

        for r in range(rows):
            for c in range(cols):

                if grid[r][c] == 1:
                    grid[r][c] = -1
                    stk.append((r,c))
                    cnt = 0

                    while stk:
                        cr, cc = stk.pop()
                        cnt += 1

                        for dr, dc in dirr:
                            nr, nc = cr+dr, cc+dc

                            if (0 <= nr < rows and
                                0 <= nc < cols and
                                grid[nr][nc] == 1):

                                grid[nr][nc] = -1
                                stk.append((nr,nc))

                    maxx = max(maxx, cnt)

        return maxx